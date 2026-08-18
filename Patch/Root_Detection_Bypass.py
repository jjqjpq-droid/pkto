"""
Root Detection Bypass Patch
- Magisk Detection Bypass
- SuperUser Detection Bypass
- System Binary Spoof
- Su Binary Detection Bypass
"""

from ..ANSI_COLORS import ANSI; C = ANSI()
from ..MODULES import IMPORT; M = IMPORT()

C_Line = f"{C.CC}{'_' * 61}"


def Root_Detection_Bypass(decompile_dir, smali_folders, isAPKEditor):
    """
    Hide root access from apps
    """
    
    print(f"\n{C_Line}\n{C.S} Patching{C.E} {C.OG}➸❥ {C.G}Root Detection Bypass\n{C_Line}")
    
    patched_count = 0
    
    root_patterns = [
        # ============== Su Binary Detection ==============
        (
            r'(const-string [pv]\d+, "/system/bin/su")[\s\S]*?(invoke-virtual \{[^\}]*\}, Ljava/io/File;->exists\(\)Z)[\s\S]*?(move-result ([pv]\d+))',
            r'\1\n    const/4 \4, 0x0',
            "/system/bin/su - not found"
        ),
        (
            r'(const-string [pv]\d+, "/system/xbin/su")[\s\S]*?(invoke-virtual \{[^\}]*\}, Ljava/io/File;->exists\(\)Z)[\s\S]*?(move-result ([pv]\d+))',
            r'\1\n    const/4 \4, 0x0',
            "/system/xbin/su - not found"
        ),
        (
            r'(const-string [pv]\d+, "/data/local/tmp/su")[\s\S]*?(invoke-virtual \{[^\}]*\}, Ljava/io/File;->exists\(\)Z)[\s\S]*?(move-result ([pv]\d+))',
            r'\1\n    const/4 \4, 0x0',
            "/data/local/tmp/su - not found"
        ),
        (
            r'(const-string [pv]\d+, "/data/adb/magisk")[\s\S]*?(invoke-virtual \{[^\}]*\}, Ljava/io/File;->exists\(\)Z)[\s\S]*?(move-result ([pv]\d+))',
            r'\1\n    const/4 \4, 0x0',
            "/data/adb/magisk - not found"
        ),
        
        # ============== Magisk Detection ==============
        (
            r'(const-string [pv]\d+, "ro\.boot\.serialno")[\s\S]*?(invoke-virtual \{[^\}]*\}, Ljava/lang/System;->getProperty\(Ljava/lang/String;\)Ljava/lang/String;)',
            r'\1\n    const-string \3, "ABCD1234"',
            "Magisk serial check - spoofed"
        ),
        (
            r'(const-string [pv]\d+, "magisk\.version")[\s\S]*?(invoke-virtual \{[^\}]*\}, Ljava/lang/System;->getProperty\(Ljava/lang/String;\)Ljava/lang/String;)',
            r'\1\n    const-string \3, ""',
            "Magisk version property - hidden"
        ),
        (
            r'(const-string [pv]\d+, "ro\.debuggable")[\s\S]*?(invoke-virtual \{[^\}]*\}, Ljava/lang/System;->getProperty\(Ljava/lang/String;\)Ljava/lang/String;)[\s\S]*?(move-result-object ([pv]\d+))',
            r'\1\n    const-string \4, "0"',
            "ro.debuggable - disabled"
        ),
        
        # ============== SuperUser Detection ==============
        (
            r'(const-string [pv]\d+, "com\.noshufou\.android\.su")[\s\S]*?(invoke-virtual \{[^\}]*\}, Landroid/content/pm/PackageManager;->getPackageInfo\([^\)]*\)Landroid/content/pm/PackageInfo;)',
            r'# SuperUser detection bypassed\n    return-void',
            "SuperUser app detection - bypassed"
        ),
        (
            r'(const-string [pv]\d+, "com\.thirdparty\.superuser")[\s\S]*?(invoke-virtual \{[^\}]*\}, Landroid/content/pm/PackageManager;->getPackageInfo\([^\)]*\)Landroid/content/pm/PackageInfo;)',
            r'# SuperUser detection bypassed\n    return-void',
            "SuperUser alternative detection - bypassed"
        ),
        (
            r'(const-string [pv]\d+, "eu\.chainfire\.supersu")[\s\S]*?(invoke-virtual \{[^\}]*\}, Landroid/content/pm/PackageManager;->getPackageInfo\([^\)]*\)Landroid/content/pm/PackageInfo;)',
            r'# SuperUser detection bypassed\n    return-void',
            "ChainFire SuperSU detection - bypassed"
        ),
        
        # ============== Xposed Detection ==============
        (
            r'(const-string [pv]\d+, "de\.robv\.android\.xposed")[\s\S]*?(invoke-virtual \{[^\}]*\}, Landroid/content/pm/PackageManager;->getPackageInfo\([^\)]*\)Landroid/content/pm/PackageInfo;)',
            r'# Xposed detection bypassed\n    return-void',
            "Xposed framework detection - bypassed"
        ),
        (
            r'(const-string [pv]\d+, "com\.topjohnwu\.magisk")[\s\S]*?(invoke-virtual \{[^\}]*\}, Landroid/content/pm/PackageManager;->getPackageInfo\([^\)]*\)Landroid/content/pm/PackageInfo;)',
            r'# Magisk Manager detection bypassed\n    return-void',
            "Magisk Manager detection - bypassed"
        ),
        
        # ============== Runtime.exec() su Check ==============
        (
            r'(const-string [pv]\d+, "su")[\s\S]*?(invoke-virtual \{[^\}]*\}, Ljava/lang/Runtime;->exec\(Ljava/lang/String;\)Ljava/lang/Process;)',
            r'# su execution disabled\n    return-object v0',
            "Runtime.exec('su') - disabled"
        ),
        (
            r'(invoke-virtual \{[^\}]*\}, Ljava/lang/Process;->getInputStream\(\)Ljava/io/InputStream;)[\s\S]*?(move-result-object ([pv]\d+))',
            r'\1\n    const/4 \3, 0x0',
            "Process.getInputStream() - null"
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
                        
                        for pattern, replacement, description in root_patterns:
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
    
    print(f"\n{C.S} Root Detection Patches Applied {C.E} {C.OG}➸❥ {C.PN}{patched_count}\n{C_Line}\n")
    
    return patched_count > 0
