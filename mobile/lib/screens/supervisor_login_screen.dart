import 'package:flutter/material.dart';

import '../models/supervisor_auth_models.dart';
import '../services/supervisor_auth_service.dart';

class SupervisorLoginScreen extends StatefulWidget {
  final SupervisorAuthService authService;
  final void Function(SupervisorLoginResponse response)? onLoginSuccess;

  const SupervisorLoginScreen({
    Key? key,
    required this.authService,
    this.onLoginSuccess,
  }) : super(key: key);

  @override
  State<SupervisorLoginScreen> createState() => _SupervisorLoginScreenState();
}

class _SupervisorLoginScreenState extends State<SupervisorLoginScreen> {
  final _formKey = GlobalKey<FormState>();
  final _emailController = TextEditingController();
  final _secretController = TextEditingController();

  bool _useMasterKey = false;
  bool _obscureSecret = true;
  bool _isLoading = false;
  String? _errorMessage;

  @override
  void dispose() {
    _emailController.dispose();
    _secretController.dispose();
    super.dispose();
  }

  Future<void> _submitLogin() async {
    // Clear previous inline error and trigger validation
    setState(() => _errorMessage = null);

    if (!_formKey.currentState!.validate()) {
      return;
    }

    setState(() => _isLoading = true);

    try {
      final response = await widget.authService.loginSupervisor(
        email: _emailController.text.trim(),
        password: _secretController.text,
        useMasterKey: _useMasterKey,
      );

      if (!mounted) return;

      if (widget.onLoginSuccess != null) {
        widget.onLoginSuccess!(response);
      } else {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text('Welcome, ${response.supervisor.supervisorName}!'),
            backgroundColor: Colors.green.shade700,
          ),
        );
      }
    } on AuthException catch (e) {
      if (!mounted) return;
      setState(() => _errorMessage = e.message);
    } catch (e) {
      if (!mounted) return;
      setState(() => _errorMessage = 'An unexpected error occurred. Please try again.');
    } finally {
      if (mounted) {
        setState(() => _isLoading = false);
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    const brandColor = Color(0xFF802B48); // OneHealth signature theme color

    return Scaffold(
      backgroundColor: Colors.white,
      appBar: AppBar(
        title: const Text(
          'Supervisor Sign In',
          style: TextStyle(fontWeight: FontWeight.w700, fontSize: 18),
        ),
        backgroundColor: brandColor,
        foregroundColor: Colors.white,
        elevation: 0,
      ),
      body: SafeArea(
        child: Center(
          child: SingleChildScrollView(
            padding: const EdgeInsets.symmetric(horizontal: 24.0, vertical: 20.0),
            child: ConstrainedBox(
              constraints: const BoxConstraints(maxWidth: 440),
              child: Form(
                key: _formKey,
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.stretch,
                  children: [
                    // Header / Badge
                    Center(
                      child: Container(
                        padding: const EdgeInsets.all(16),
                        decoration: BoxDecoration(
                          color: brandColor.withOpacity(0.08),
                          shape: BoxShape.circle,
                        ),
                        child: Icon(
                          _useMasterKey ? Icons.vpn_key_rounded : Icons.admin_panel_settings_rounded,
                          size: 48,
                          color: brandColor,
                        ),
                      ),
                    ),
                    const SizedBox(height: 16),
                    Text(
                      _useMasterKey ? 'Master Key Access' : 'Supervisor Portal',
                      textAlign: TextAlign.center,
                      style: const TextStyle(
                        fontSize: 22,
                        fontWeight: FontWeight.bold,
                        color: Color(0xFF1E293B),
                      ),
                    ),
                    const SizedBox(height: 6),
                    Text(
                      _useMasterKey
                          ? 'Authenticate an active supervisor account with the private Master Key'
                          : 'Sign in to access volunteer approvals and supervisor dashboard',
                      textAlign: TextAlign.center,
                      style: TextStyle(fontSize: 13, color: Colors.grey.shade600),
                    ),
                    const SizedBox(height: 24),

                    // Inline Error Message Box
                    if (_errorMessage != null) ...[
                      Container(
                        padding: const EdgeInsets.all(12),
                        decoration: BoxDecoration(
                          color: Colors.red.shade50,
                          borderRadius: BorderRadius.circular(8),
                          border: Border.all(color: Colors.red.shade200),
                        ),
                        child: Row(
                          children: [
                            Icon(Icons.error_outline, color: Colors.red.shade700, size: 20),
                            const SizedBox(width: 10),
                            Expanded(
                              child: Text(
                                _errorMessage!,
                                style: TextStyle(
                                  color: Colors.red.shade900,
                                  fontSize: 13,
                                  fontWeight: FontWeight.w500,
                                ),
                              ),
                            ),
                          ],
                        ),
                      ),
                      const SizedBox(height: 16),
                    ],

                    // Email Field
                    TextFormField(
                      controller: _emailController,
                      keyboardType: TextInputType.emailAddress,
                      autocorrect: false,
                      enabled: !_isLoading,
                      decoration: InputDecoration(
                        labelText: 'Supervisor E-mail',
                        hintText: 'name@onehealth.in',
                        prefixIcon: const Icon(Icons.email_outlined),
                        border: OutlineInputBorder(borderRadius: BorderRadius.circular(8)),
                        focusedBorder: OutlineInputBorder(
                          borderRadius: BorderRadius.circular(8),
                          borderSide: const BorderSide(color: brandColor, width: 2),
                        ),
                      ),
                      validator: (value) {
                        if (value == null || value.trim().isEmpty) {
                          return 'Please enter your supervisor e-mail.';
                        }
                        final emailRegex = RegExp(r'^[^@]+@[^@]+\.[^@]+');
                        if (!emailRegex.hasMatch(value.trim())) {
                          return 'Please enter a valid e-mail address.';
                        }
                        return null;
                      },
                    ),
                    const SizedBox(height: 16),

                    // Secret / Password / Master Key Field
                    TextFormField(
                      controller: _secretController,
                      obscureText: _obscureSecret,
                      enabled: !_isLoading,
                      decoration: InputDecoration(
                        labelText: _useMasterKey ? 'Master Key' : 'Password',
                        hintText: _useMasterKey ? 'Enter private master key' : 'Enter your password',
                        prefixIcon: Icon(
                          _useMasterKey ? Icons.key_rounded : Icons.lock_outline_rounded,
                        ),
                        suffixIcon: IconButton(
                          icon: Icon(
                            _obscureSecret ? Icons.visibility_outlined : Icons.visibility_off_outlined,
                            color: Colors.grey.shade600,
                          ),
                          onPressed: () {
                            setState(() => _obscureSecret = !_obscureSecret);
                          },
                        ),
                        border: OutlineInputBorder(borderRadius: BorderRadius.circular(8)),
                        focusedBorder: OutlineInputBorder(
                          borderRadius: BorderRadius.circular(8),
                          borderSide: const BorderSide(color: brandColor, width: 2),
                        ),
                      ),
                      validator: (value) {
                        if (value == null || value.isEmpty) {
                          return _useMasterKey
                              ? 'Please enter the Master Key.'
                              : 'Please enter your password.';
                        }
                        return null;
                      },
                    ),
                    const SizedBox(height: 12),

                    // "Use Master Key" Checkbox
                    CheckboxListTile(
                      title: const Text(
                        'Use Master Key',
                        style: TextStyle(
                          fontSize: 14,
                          fontWeight: FontWeight.w600,
                          color: Color(0xFF334155),
                        ),
                      ),
                      subtitle: const Text(
                        'Authenticate via backend break-glass key without standard password',
                        style: TextStyle(fontSize: 11, color: Color(0xFF64748B)),
                      ),
                      value: _useMasterKey,
                      activeColor: brandColor,
                      controlAffinity: ListTileControlAffinity.leading,
                      contentPadding: EdgeInsets.zero,
                      onChanged: _isLoading
                          ? null
                          : (checked) {
                              setState(() {
                                _useMasterKey = checked ?? false;
                                _errorMessage = null;
                              });
                            },
                    ),
                    const SizedBox(height: 20),

                    // Submit Button with Loading Indicator
                    ElevatedButton(
                      onPressed: _isLoading ? null : _submitLogin,
                      style: ElevatedButton.styleFrom(
                        backgroundColor: brandColor,
                        foregroundColor: Colors.white,
                        disabledBackgroundColor: brandColor.withOpacity(0.6),
                        padding: const EdgeInsets.symmetric(vertical: 14),
                        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(8)),
                        elevation: 1,
                      ),
                      child: _isLoading
                          ? const SizedBox(
                              height: 20,
                              width: 20,
                              child: CircularProgressIndicator(
                                strokeWidth: 2,
                                valueColor: AlwaysStoppedAnimation<Color>(Colors.white),
                              ),
                            )
                          : Text(
                              _useMasterKey ? 'Sign In with Master Key' : 'Sign In',
                              style: const TextStyle(fontSize: 15, fontWeight: FontWeight.bold),
                            ),
                    ),
                  ],
                ),
              ),
            ),
          ),
        ),
      ),
    );
  }
}

