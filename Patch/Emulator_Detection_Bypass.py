"""
Emulator Detection Bypass Patch
- Android Emulator Detection
- Genymotion Detection
- QEMU Detection
- Bluestacks Detection
"""

from ..ANSI_COLORS import ANSI; C = ANSI()
from ..MODULES import IMPORT; M = IMPORT()

C_Line = f"{C.CC}{'_' * 61}"


def Emulator_Detection_Bypass(decompile_dir, smali_folders, isAPKEditor):
    """
    Hide emulator detection - spoof device as real hardware
    """
    
    print(f"\n{C_Line}\n{C.S} Patching{C.E} {C.OG}➸❥ {C.G}Emulator Detection Bypass\n{C_Line}")
    
    patched_count = 0
    
    emulator_patterns = [
        # ============== QEMU Detection ==============
        (
            r'(const-string [pv]\d+, "ro\.kernel\.qemu")[\s\S]*?(invoke-virtual \{[^\}]*\}, Ljava/lang/System;->getProperty\(Ljava/lang/String;\)Ljava/lang/String;)[\s\S]*?(move-result-object ([pv]\d+))',
            r'\1\n    const-string \4, ""',
            "ro.kernel.qemu property - hidden"
        ),
        (
            r'(const-string [pv]\d+, "init\.svc\.qemud")[\s\S]*?(invoke-virtual \{[^\}]*\}, Ljava/lang/System;->getProperty\(Ljava/lang/String;\)Ljava/lang/String;)[\s\S]*?(move-result-object ([pv]\d+))',
            r'\1\n    const-string \4, ""',
            "init.svc.qemud property - hidden"
        ),
        
        # ============== Android Emulator Detection ==============
        (
            r'(const-string [pv]\d+, "ro\.hardware\.activity_recognition")[\s\S]*?(invoke-virtual \{[^\}]*\}, Ljava/lang/System;->getProperty\(Ljava/lang/String;\)Ljava/lang/String;)[\s\S]*?(move-result-object ([pv]\d+))',
            r'\1\n    const-string \4, "generic"',
            "Android emulator hardware detection - spoofed"
        ),
        (
            r'(const-string [pv]\d+, "ro\.boot\.serialno")[\s\S]*?(invoke-virtual \{[^\}]*\}, Ljava/lang/System;->getProperty\(Ljava/lang/String;\)Ljava/lang/String;)[\s\S]*?(move-result-object ([pv]\d+))',
            r'\1\n    const-string \4, "EMULATOR12345678"',
            "ro.boot.serialno - legitimate serial"
        ),
        
        # ============== Genymotion Detection ==============
        (
            r'(const-string [pv]\d+, "ro\.product\.manufacturer")[\s\S]*?(invoke-virtual \{[^\}]*\}, Ljava/lang/System;->getProperty\(Ljava/lang/String;\)Ljava/lang/String;)[\s\S]*?(move-result-object ([pv]\d+))',
            r'\1\n    const-string \4, "Samsung"',
            "ro.product.manufacturer - spoofed"
        ),
        (
            r'(const-string [pv]\d+, "ro\.product\.model")[\s\S]*?(invoke-virtual \{[^\}]*\}, Ljava/lang/System;->getProperty\(Ljava/lang/String;\)Ljava/lang/String;)[\s\S]*?(move-result-object ([pv]\d+))',
            r'\1\n    const-string \4, "SM-G950F"',
            "ro.product.model - real device spoofed"
        ),
        
        # ============== Build Properties Emulator Check ==============
        (
            r'(const-string [pv]\d+, "ro\.build\.fingerprint")[\s\S]*?(invoke-static \{[^\}]*\}, Landroid/os/Build;->getFingerprint\(\)Ljava/lang/String;)[\s\S]*?(move-result-object ([pv]\d+))',
            r'\1\n    const-string \4, "samsung/hero2qltevzw/hero2qltevzw:12/SP1A.210812.015/R38Q1:user/release-keys"',
            "Build.fingerprint - spoofed as real device"
        ),
        (
            r'(const-string [pv]\d+, "ro \.build\.tags")[\s\S]*?(invoke-virtual \{[^\}]*\}, Ljava/lang/System;->getProperty\(Ljava/lang/String;\)Ljava/lang/String;)[\s\S]*?(move-result-object ([pv]\d+))',
            r'\1\n    const-string \4, "release-keys"',
            "Build tags - production device"
        ),
        
        # ============== Telephony Emulator Detection ==============
        (
            r'(const-string [pv]\d+, "ro \.com\.google\.clientidbase")[\s\S]*?(invoke-virtual \{[^\}]*\}, Ljava/lang/System;->getProperty\(Ljava/lang/String;\)Ljava/lang/String;)[\s\S]*?(move-result-object ([pv]\d+))',
            r'\1\n    const-string \4, "android-samsung"',
            "Google clientidbase - legitimate device"
        ),
        (
            r'(invoke-virtual \{[^\}]*\}, Landroid/telephony/TelephonyManager;->getDeviceId\(\)Ljava/lang/String;)[\s\S]*?(move-result-object ([pv]\d+))',
            r'\1\n    const-string \3, "354567890123456"',
            "TelephonyManager IMEI - legitimate"
        ),
        
        # ============== System Properties Check ==============
        (
            r'(const-string [pv]\d+, "ro\.secure")[\s\S]*?(invoke-virtual \{[^\}]*\}, Ljava/lang/System;->getProperty\(Ljava/lang/String;\)Ljava/lang/String;)[\s\S]*?(move-result-object ([pv]\d+))',
            r'\1\n    const-string \4, "1"',
            "ro.secure - production device"
        ),
        (
            r'(const-string [pv]\d+, "ro \.debuggable")[\s\S]*?(invoke-virtual \{[^\}]*\}, Ljava/lang/System;->getProperty\(Ljava/lang/String;\)Ljava/lang/String;)[\s\S]*?(move-result-object ([pv]\d+))',
            r'\1\n    const-string \4, "0"',
            "ro.debuggable - disabled on real device"
        ),
        
        # ============== SharedLibrary System Features ==============
        (
            r'(const-string [pv]\d+, "android\.hardware\.telephony\.gsm")[\s\S]*?(invoke-virtual \{[^\}]*\}, Landroid/content/pm/PackageManager;->hasSystemFeature\(Ljava/lang/String;\)Z)[\s\S]*?(move-result ([pv]\d+))',
            r'\1\n    const/4 \3, 0x1',
            "Telephony GSM feature - available"
        ),
        (
            r'(const-string [pv]\d+, "android \.hardware\.nfc")[\s\S]*?(invoke-virtual \{[^\}]*\}, Landroid/content/pm/PackageManager;->hasSystemFeature\(Ljava/lang/String;\)Z)[\s\S]*?(move-result ([pv]\d+))',
            r'\1\n    const/4 \3, 0x1',
            "NFC feature - available on real device"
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
                        
                        for pattern, replacement, description in emulator_patterns:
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
    
    print(f"\n{C.S} Emulator Detection Patches Applied {C.E} {C.OG}➸❥ {C.PN}{patched_count}\n{C_Line}\n")
    
    return patched_count > 0
