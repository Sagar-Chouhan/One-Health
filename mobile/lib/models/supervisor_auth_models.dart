class SupervisorLoginRequest {
  final String email;
  final String password;
  final bool useMasterKey;

  const SupervisorLoginRequest({
    required this.email,
    required this.password,
    this.useMasterKey = false,
  });

  Map<String, dynamic> toJson() {
    return {
      'email': email.trim(),
      'password': password,
      'use_master_key': useMasterKey,
    };
  }
}

class SupervisorProfile {
  final int supervisorId;
  final String supervisorCode;
  final String supervisorName;
  final String? designation;
  final int? departmentId;
  final String? departmentName;
  final String? email;
  final int? stateLgdCode;
  final String? stateName;
  final int? districtLgdCode;
  final String? districtName;
  final int? blockLgdCode;
  final String? blockName;

  SupervisorProfile({
    required this.supervisorId,
    required this.supervisorCode,
    required this.supervisorName,
    this.designation,
    this.departmentId,
    this.departmentName,
    this.email,
    this.stateLgdCode,
    this.stateName,
    this.districtLgdCode,
    this.districtName,
    this.blockLgdCode,
    this.blockName,
  });

  factory SupervisorProfile.fromJson(Map<String, dynamic> json) {
    return SupervisorProfile(
      supervisorId: json['supervisor_id'] as int,
      supervisorCode: json['supervisor_code'] as String? ?? '',
      supervisorName: json['supervisor_name'] as String? ?? '',
      designation: json['designation'] as String?,
      departmentId: json['department_id'] as int?,
      departmentName: json['department_name'] as String?,
      email: json['email'] as String?,
      stateLgdCode: json['state_lgd_code'] as int?,
      stateName: json['state_name'] as String?,
      districtLgdCode: json['district_lgd_code'] as int?,
      districtName: json['district_name'] as String?,
      blockLgdCode: json['block_lgd_code'] as int?,
      blockName: json['block_name'] as String?,
    );
  }
}

class SupervisorLoginResponse {
  final String accessToken;
  final String tokenType;
  final int expiresIn;
  final SupervisorProfile supervisor;

  SupervisorLoginResponse({
    required this.accessToken,
    required this.tokenType,
    required this.expiresIn,
    required this.supervisor,
  });

  factory SupervisorLoginResponse.fromJson(Map<String, dynamic> json) {
    return SupervisorLoginResponse(
      accessToken: json['access_token'] as String,
      tokenType: json['token_type'] as String? ?? 'bearer',
      expiresIn: json['expires_in'] as int? ?? 172800,
      supervisor: SupervisorProfile.fromJson(
        json['supervisor'] as Map<String, dynamic>,
      ),
    );
  }
}

