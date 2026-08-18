"""
Hardware Attestation & Tamper Detection Bypass
- Play Integrity API Bypass
- SafetyNet API Bypass
- CTS Check Bypass
- APK Signature Bypass
- Tamper Detection Bypass
"""

from ..ANSI_COLORS import ANSI; C = ANSI()
from ..MODULES import IMPORT; M = IMPORT()

C_Line = f"{C.CC}{'_' * 61}"


def Hardware_Attestation_Bypass(decompile_dir, smali_folders, isAPKEditor):
    """
    Bypass hardware attestation, SafetyNet, Play Integrity checks
    """
    
    print(f"\n{C_Line}\n{C.S} Patching{C.E} {C.OG}➸❥ {C.G}Hardware Attestation & Tamper Detection Bypass\n{C_Line}")
    
    patched_count = 0
    
    attestation_patterns = [
        # ============== Play Integrity API Bypass ==============
        (
            r'(const-string [pv]\d+, "com \.google\.android\.gms\.playintegrity\.PlayIntegrityManager")[\s\S]*?(invoke-virtual \{[^\}]*\}, Landroid/content/pm/PackageManager;->getApplicationInfo\(Ljava/lang/String;I\)Landroid/content/pm/ApplicationInfo;)',
            r'# Play Integrity bypassed\n    return-void',
            "Play Integrity API - bypassed"
        ),
        (
            r'(invoke-virtual \{[^\}]*\}, Lcom/google/android/gms/playintegrity/PlayIntegrityManager;->requestIntegrityToken\([^\)]*\)Lcom/google/android/gms/tasks/Task;)',
            r'# Integrity token request bypassed\n    const/4 v0, 0x0\n    return-object v0',
            "Play Integrity token request - bypassed"
        ),
        
        # ============== SafetyNet API Bypass ==============
        (
            r'(const-string [pv]\d+, "com \.google\.android\.gms\.safetynet\.SafetyNetClient")[\s\S]*?(invoke-static \{[^\}]*\}, Lcom/google/android/gms/safetynet/SafetyNet;->getClient\(Landroid/content/Context;\)Lcom/google/android/gms/safetynet/SafetyNetClient;)',
            r'# SafetyNet API bypassed\n    const/4 v0, 0x0\n    return-object v0',
            "SafetyNet client - bypassed"
        ),
        (
            r'(invoke-virtual \{[^\}]*\}, Lcom/google/android/gms/safetynet/SafetyNetClient;->attest\([^\)]*\)Lcom/google/android/gms/tasks/Task;)',
            r'# SafetyNet attestation bypassed\n    const/4 v0, 0x1\n    return-object v0',
            "SafetyNet attestation - bypassed"
        ),
        
        # ============== CTS Compatibility Check ==============
        (
            r'(const-string [pv]\d+, "ro \.build\.characteristics")[\s\S]*?(invoke-virtual \{[^\}]*\}, Ljava/lang/System;->getProperty\(Ljava/lang/String;\)Ljava/lang/String;)[\s\S]*?(move-result-object ([pv]\d+))',
            r'\1\n    const-string \4, "phone"',
            "ro.build.characteristics - device (not emulator)"
        ),
        (
            r'(const-string [pv]\d+, "ro \.build\.version\.release")[\s\S]*?(invoke-virtual \{[^\}]*\}, Ljava/lang/System;->getProperty\(Ljava/lang/String;\)Ljava/lang/String;)[\s\S]*?(move-result-object ([pv]\d+))',
            r'\1\n    const-string \4, "13.0"',
            "Build version release - legitimate"
        ),
        
        # ============== Build.VERSION Checks ==============
        (
            r'(sget [pv]\d+, Landroid/os/Build;->FINGERPRINT:Ljava/lang/String;)[\s\S]*?(move-result-object ([pv]\d+))',
            r'\1\n    const-string \3, "samsung/hero2qltevzw/hero2qltevzw:13/R38Q1:user/release-keys"',
            "Build.FINGERPRINT - legitimate fingerprint"
        ),
        (
            r'(sget [pv]\d+, Landroid/os/Build;->TAGS:Ljava/lang/String;)[\s\S]*?(move-result-object ([pv]\d+))',
            r'\1\n    const-string \3, "release-keys"',
            "Build.TAGS - production tags"
        ),
        (
            r'(sget [pv]\d+, Landroid/os/Build;->DEVICE:Ljava/lang/String;)[\s\S]*?(move-result-object ([pv]\d+))',
            r'\1\n    const-string \3, "hero2qltevzw"',
            "Build.DEVICE - real device"
        ),
        
        # ============== Tamper Detection ==============
        (
            r'(invoke-virtual \{[^\}]*\}, Landroid/content/pm/PackageManager;->getPackageInfo\(Ljava/lang/String;I\)Landroid/content/pm/PackageInfo;)[\s\S]*?(move-result-object ([pv]\d+))',
            r'\1\n    const/4 \3, 0x0',
            "PackageInfo tampering detection - bypassed"
        ),
        (
            r'(invoke-virtual \{[^\}]*\}, Landroid/content/pm/PackageInfo;->signatures:\[Landroid/content/pm/Signature;)[\s\S]*?(move-result-object ([pv]\d+))',
            r'\1\n    const-string \3, "legitimate_signature"',
            "APK signatures - legitimate"
        ),
        
        # ============== Certificate Validation Bypass ==============
        (
            r'(\.method [^(]*validateCertificate\([^\)]*Ljava/security/cert/X509Certificate;[^\)]*\)Z)[\s\S]*?(\.end method)',
            r'\1\n'
            r'    .locals 0\n'
            r'    const/4 v0, 0x1\n'
            r'    return v0\n'
            r'\2',
            "Certificate validation - always valid"
        ),
        (
            r'(\.method [^(]*verifyCertificateChain\([^\)]*\)Z)[\s\S]*?(\.end method)',
            r'\1\n'
            r'    .locals 0\n'
            r'    const/4 v0, 0x1\n'
            r'    return v0\n'
            r'\2',
            "Certificate chain verification - bypassed"
        ),
        
        # ============== File Integrity Check ==============
        (
            r'(const-string [pv]\d+, "/data/app")[\s\S]*?(invoke-virtual \{[^\}]*\}, Ljava/io/File;->listFiles\(\)\[Ljava/io/File;)',
            r'# File integrity monitoring bypassed\n    return-object v0',
            "File integrity monitoring - bypassed"
        ),
        (
            r'(invoke-virtual \{[^\}]*\}, Ljava/util/zip/ZipFile;->getEntry\(Ljava/lang/String;\)Ljava/util/zip/ZipEntry;)[\s\S]*?(move-result-object ([pv]\d+))',
            r'\1\n    const/4 \3, 0x0',
            "APK file entry checking - bypassed"
        ),
        
        # ============== DeviceProperties Integrity ==============
        (
            r'(const-string [pv]\d+, "ro \.product\.first_api_level")[\s\S]*?(invoke-virtual \{[^\}]*\}, Ljava/lang/System;->getProperty\(Ljava/lang/String;\)Ljava/lang/String;)[\s\S]*?(move-result-object ([pv]\d+))',
            r'\1\n    const-string \4, "30"',
            "ro.product.first_api_level - legitimate level"
        ),
        (
            r'(const-string [pv]\d+, "ro \.vendor\.fingerprint")[\s\S]*?(invoke-virtual \{[^\}]*\}, Ljava/lang/System;->getProperty\(Ljava/lang/String;\)Ljava/lang/String;)[\s\S]*?(move-result-object ([pv]\d+))',
            r'\1\n    const-string \4, "samsung/hero2qltevzw/hero2qltevzw:13:R38Q1:user/release-keys"',
            "Vendor fingerprint - legitimate"
        ),
    ]
    
    for smali_folder in smali_folders:
        for root, dirs, files in M.os.walk(smali_folder):
            for file in files:
                if file.endswith('.smali'):
                    smali_path = M.os.path.join(root, file)
                    
                    try:
                        with open(smali_path, 'r', encoding='utf-8', errors='ignore') as f:
                            content = f.read()
                        
                        original_content = content
                        
                        for pattern, replacement, description in attestation_patterns:
                            matches = M.re.finditer(pattern, content)
                            for match in matches:
                                content = M.re.sub(pattern, replacement, content, count=1)
                                patched_count += 1
                                print(f"{C.S} Patched {C.E} {C.OG}➸ {C.G}{description}{C.C}")
                        
                        if content != original_content:
                            with open(smali_path, 'w', encoding='utf-8') as f:
                                f.write(content)
                    
                    except Exception as e:
                        pass
    
    print(f"\n{C.S} Hardware Attestation Patches Applied {C.E} {C.OG}➸❥ {C.PN}{patched_count}\n{C_Line}\n")
    
    return patched_count > 0
