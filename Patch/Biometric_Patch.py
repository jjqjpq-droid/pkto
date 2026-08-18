"""
Biometric Authentication Bypass Patch
- Fingerprint Bypass
- Face Recognition Bypass
- Iris Recognition Bypass
- Biometric Prompt Bypass
"""

from ..ANSI_COLORS import ANSI; C = ANSI()
from ..MODULES import IMPORT; M = IMPORT()

C_Line = f"{C.CC}{'_' * 61}"


def Biometric_Patch(decompile_dir, smali_folders, isAPKEditor):
    """
    Bypass BiometricPrompt, FingerprintManager, FaceDetection, IrisRecognition
    """
    
    print(f"\n{C_Line}\n{C.S} Patching{C.E} {C.OG}➸❥ {C.G}Biometric Authentication\n{C_Line}")
    
    patched_count = 0
    
    biometric_patterns = [
        # ============== BiometricPrompt Bypass ==============
        (
            r'(invoke-virtual \{[^\}]*\}, Landroidx/biometric/BiometricPrompt;->authenticate\([^\)]*\)V)',
            r'# Biometric authentication bypassed\n    return-void',
            "BiometricPrompt.authenticate() bypassed"
        ),
        (
            r'(\.method [^(]*onAuthenticationSucceeded\([^\)]*\)V)[\s\S]*?(\.end method)',
            r'\1\n'
            r'    .locals 0\n'
            r'    return-void\n'
            r'\2',
            "BiometricPrompt.onAuthenticationSucceeded() auto-success"
        ),
        (
            r'(invoke-virtual \{[^\}]*\}, Landroid/hardware/fingerprint/FingerprintManager;->authenticate\([^\)]*\)V)',
            r'# Fingerprint authentication bypassed\n    return-void',
            "FingerprintManager.authenticate() bypassed"
        ),
        
        # ============== Fingerprint Detection Bypass ==============
        (
            r'(invoke-virtual \{[^\}]*\}, Landroid/hardware/fingerprint/FingerprintManager;->hasEnrolledFingerprints\(\)Z)[\s\S]*?(move-result ([pv]\d+))',
            r'\1\n    const/4 \3, 0x1',
            "Fingerprint enrollment check - return true"
        ),
        (
            r'(invoke-virtual \{[^\}]*\}, Landroid/hardware/fingerprint/FingerprintManager;->isHardwareDetected\(\)Z)[\s\S]*?(move-result ([pv]\d+))',
            r'\1\n    const/4 \3, 0x1',
            "Fingerprint hardware detection - return true"
        ),
        
        # ============== BiometricManager Bypass ==============
        (
            r'(invoke-virtual \{[^\}]*\}, Landroidx/biometric/BiometricManager;->canAuthenticate\(\)I)[\s\S]*?(move-result ([pv]\d+))',
            r'\1\n    const/4 \3, 0x0',
            "BiometricManager.canAuthenticate() - return BIOMETRIC_SUCCESS"
        ),
        (
            r'(invoke-virtual \{[^\}]*\}, Landroidx/biometric/BiometricManager;->canAuthenticate\(I\)I)[\s\S]*?(move-result ([pv]\d+))',
            r'\1\n    const/4 \3, 0x0',
            "BiometricManager.canAuthenticate(authenticators) - return BIOMETRIC_SUCCESS"
        ),
        
        # ============== Face Recognition Bypass ==============
        (
            r'(invoke-virtual \{[^\}]*\}, Landroid/hardware/face/FaceManager;->authenticate\([^\)]*\)V)',
            r'# Face recognition bypassed\n    return-void',
            "FaceManager.authenticate() bypassed"
        ),
        (
            r'(invoke-virtual \{[^\}]*\}, Landroid/hardware/face/FaceManager;->hasEnrolledTemplates\(\)Z)[\s\S]*?(move-result ([pv]\d+))',
            r'\1\n    const/4 \3, 0x1',
            "FaceManager enrollment check - return true"
        ),
        
        # ============== Iris Recognition Bypass ==============
        (
            r'(invoke-virtual \{[^\}]*\}, Landroid/hardware/iris/IrisManager;->authenticate\([^\)]*\)V)',
            r'# Iris recognition bypassed\n    return-void',
            "IrisManager.authenticate() bypassed"
        ),
        (
            r'(invoke-virtual \{[^\}]*\}, Landroid/hardware/iris/IrisManager;->hasEnrolledIrises\(\)Z)[\s\S]*?(move-result ([pv]\d+))',
            r'\1\n    const/4 \3, 0x1',
            "IrisManager enrollment check - return true"
        ),
        
        # ============== BiometricCallback Success ==============
        (
            r'(\.method [^(]*onAuthenticationError\([^\)]*\)V)[\s\S]*?(\.end method)',
            r'\1\n'
            r'    .locals 0\n'
            r'    return-void\n'
            r'\2',
            "Bypass authentication errors"
        ),
        (
            r'(\.method [^(]*onAuthenticationFailed\(\)V)[\s\S]*?(\.end method)',
            r'\1\n'
            r'    .locals 0\n'
            r'    return-void\n'
            r'\2',
            "Bypass authentication failure callback"
        ),
        
        # ============== Biometric Availability Check ==============
        (
            r'(const-string [pv]\d+, "fingerprint")[\s\S]*?(invoke-virtual \{[^\}]*\}, Landroid/content/pm/PackageManager;->hasSystemFeature\(Ljava/lang/String;\)Z)[\s\S]*?(move-result ([pv]\d+))',
            r'\1\n    const/4 \4, 0x1',
            "Fingerprint feature detection - return true"
        ),
        (
            r'(const-string [pv]\d+, "android\.hardware\.biometric\.face")[\s\S]*?(invoke-virtual \{[^\}]*\}, Landroid/content/pm/PackageManager;->hasSystemFeature\(Ljava/lang/String;\)Z)[\s\S]*?(move-result ([pv]\d+))',
            r'\1\n    const/4 \4, 0x1',
            "Face recognition feature detection - return true"
        ),
        
        # ============== BiometricCallback Interface ==============
        (
            r'(implements Landroid/hardware/biometric/BiometricPrompt\$AuthenticationCallback;)',
            r'# Biometric callback implemented',
            "Biometric callback interface"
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
                        
                        for pattern, replacement, description in biometric_patterns:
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
    
    print(f"\n{C.S} Biometric Patches Applied {C.E} {C.OG}➸❥ {C.PN}{patched_count}\n{C_Line}\n")
    
    return patched_count > 0
