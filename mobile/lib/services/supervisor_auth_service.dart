import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'package:http/http.dart' as http;

import '../models/supervisor_auth_models.dart';

class AuthException implements Exception {
  final String message;
  final int? statusCode;

  AuthException(this.message, {this.statusCode});

  @override
  String toString() => message;
}

class SupervisorAuthService {
  final String baseUrl;
  final http.Client _client;

  SupervisorAuthService({
    required this.baseUrl,
    http.Client? client,
  }) : _client = client ?? http.Client();

  /// Authenticates a supervisor using e-mail and either their password or the Master Key.
  /// When [useMasterKey] is false, standard password authentication is performed.
  /// When [useMasterKey] is true, backend constant-time Master Key authentication is evaluated.
  Future<SupervisorLoginResponse> loginSupervisor({
    required String email,
    required String password,
    bool useMasterKey = false,
  }) async {
    final uri = Uri.parse('$baseUrl/api/supervisors/login');
    final requestBody = SupervisorLoginRequest(
      email: email,
      password: password,
      useMasterKey: useMasterKey,
    ).toJson();

    try {
      final response = await _client
          .post(
            uri,
            headers: {
              'Content-Type': 'application/json',
              'Accept': 'application/json',
            },
            body: jsonEncode(requestBody),
          )
          .timeout(const Duration(seconds: 15));

      if (response.statusCode == 200) {
        final decoded = jsonDecode(response.body) as Map<String, dynamic>;
        return SupervisorLoginResponse.fromJson(decoded);
      }

      // Handle expected HTTP error codes
      final Map<String, dynamic>? errorBody = _tryParseJson(response.body);
      final detail = errorBody?['detail'] as String?;

      if (response.statusCode == 401) {
        throw AuthException(
          detail ?? 'Incorrect e-mail or credentials.',
          statusCode: 401,
        );
      } else if (response.statusCode == 403) {
        throw AuthException(
          detail ?? 'This supervisor account is inactive or forbidden.',
          statusCode: 403,
        );
      } else if (response.statusCode == 429) {
        throw AuthException(
          detail ?? 'Too many failed login attempts. Please wait 15 minutes before trying again.',
          statusCode: 429,
        );
      } else {
        throw AuthException(
          detail ?? 'Authentication failed. (HTTP ${response.statusCode})',
          statusCode: response.statusCode,
        );
      }
    } on SocketException {
      throw AuthException('Cannot connect to the server. Please check your internet connection.');
    } on TimeoutException {
      throw AuthException('The login request timed out. Please try again.');
    } on FormatException {
      throw AuthException('Unexpected response from server.');
    }
  }

  Map<String, dynamic>? _tryParseJson(String source) {
    try {
      return jsonDecode(source) as Map<String, dynamic>?;
    } catch (_) {
      return null;
    }
  }

  void dispose() {
    _client.close();
  }
}

