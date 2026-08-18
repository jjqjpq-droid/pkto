"""
Debugger Detection Bypass Patch
- Android Debugger Detection
- JDWP Detection
- StudioProfiler Detection
- Process Monitoring Bypass
"""

from ..ANSI_COLORS import ANSI; C = ANSI()
from ..MODULES import IMPORT; M = IMPORT()

C_Line = f"{C.CC}{'_' * 61}"


def Debugger_Detection_Bypass(decompile_dir, smali_folders, isAPKEditor):
    """
    Hide debugger attachment and debugging modes
    """
    
    print(f"\n{C_Line}\n{C.S} Patching{C.E} {C.OG}➸❥ {C.G}Debugger Detection Bypass\n{C_Line}")
    
    patched_count = 0
    
    debugger_patterns = [
        # ============== JDWP Detection ==============
        (
            r'(invoke-static \{\}, Landroid/os/Debug;->isDebuggerConnected\(\)Z)[\s\S]*?(move-result ([pv]\d+))',
            r'\1\n    const/4 \3, 0x0',
            "Debug.isDebuggerConnected() - not connected"
        ),
        (
            r'(invoke-static \{\}, Landroid/os/Debug;->waitingForDebugger\(\)Z)[\s\S]*?(move-result ([pv]\d+))',
            r'\1\n    const/4 \3, 0x0',
            "Debug.waitingForDebugger() - not waiting"
        ),
        
        # ============== System Debuggable Property ==============
        (
            r'(const-string [pv]\d+, "ro \.debuggable")[\s\S]*?(invoke-virtual \{[^\}]*\}, Ljava/lang/System;->getProperty\(Ljava/lang/String;\)Ljava/lang/String;)[\s\S]*?(move-result-object ([pv]\d+))',
            r'\1\n    const-string \4, "0"',
            "ro.debuggable property - disabled"
        ),
        
        # ============== Runtime.exec() Debugger Check ==============
        (
            r'(const-string [pv]\d+, "ps")[\s\S]*?(invoke-virtual \{[^\}]*\}, Ljava/lang/Runtime;->exec\(Ljava/lang/String;\)Ljava/lang/Process;)',
            r'# Process detection bypassed\n    return-object v0',
            "ps command - disabled"
        ),
        (
            r'(const-string [pv]\d+, "pgrep")[\s\S]*?(invoke-virtual \{[^\}]*\}, Ljava/lang/Runtime;->exec\(Ljava/lang/String;\)Ljava/lang/Process;)',
            r'# Process detection bypassed\n    return-object v0',
            "pgrep command - disabled"
        ),
        
        # ============== StudioProfiler Detection ==============
        (
            r'(const-string [pv]\d+, "com \.android\.studio\.profiler")[\s\S]*?(invoke-virtual \{[^\}]*\}, Landroid/content/pm/PackageManager;->getPackageInfo\([^\)]*\)Landroid/content/pm/PackageInfo;)',
            r'# Studio Profiler detection bypassed\n    return-void',
            "Studio Profiler detection - bypassed"
        ),
        
        # ============== Trace Detection ==============
        (
            r'(invoke-static \{\}, Landroid/os/Debug;->isDebuggerConnected\(\)Z)',
            r'const/4 v0, 0x0\n    return v0',
            "Trace detection - disabled"
        ),
        (
            r'(invoke-static \{[^\}]*\}, Landroid/os/SystemProperties;->get\(Ljava/lang/String;Ljava/lang/String;\)Ljava/lang/String;)[\s\S]*?(const-string [pv]\d+, "init \.svc\.debuggerd")',
            r'\1\n    const-string \2, ""',
            "debuggerd service - hidden"
        ),
        
        # ============== Process Monitor Bypass ==============
        (
            r'(const-string [pv]\d+, "android \.intent\.action\.PACKAGE_REMOVED")[\s\S]*?(invoke-virtual \{[^\}]*\}, Landroid/content/IntentFilter;->addAction\(Ljava/lang/String;\)V)',
            r'# Package removal monitoring disabled\n    return-void',
            "Package monitoring - disabled"
        ),
        (
            r'(\.method [^(]*onReceive\(Landroid/content/Context;Landroid/content/Intent;\)V)[\s\S]*?(if-eqz [pv]\d+, :cond_[0-9a-f]+)[\s\S]*?(const-string [pv]\d+, "android \.intent\.extra\.REPLACING")',
            r'\1\n    .locals 0\n    return-void',
            "Intent broadcast monitoring - bypassed"
        ),
        
        # ============== Trace File Bypass ==============
        (
            r'(const-string [pv]\d+, "/proc/self/status")[\s\S]*?(invoke-virtual \{[^\}]*\}, Ljava/io/File;->exists\(\)Z)[\s\S]*?(move-result ([pv]\d+))',
            r'\1\n    const/4 \4, 0x0',
            "/proc/self/status check - bypassed"
        ),
        (
            r'(const-string [pv]\d+, "TracerPid:")[\s\S]*?(invoke-virtual \{[^\}]*\}, Ljava/lang/String;->contains\(Ljava/lang/CharSequence;\)Z)[\s\S]*?(move-result ([pv]\d+))',
            r'\1\n    const/4 \4, 0x0',
            "TracerPid detection - bypassed"
        ),
        
        # ============== Android Studio Attachment ==============
        (
            r'(const-string [pv]\d+, "com \.android\.studio")[\s\S]*?(invoke-virtual \{[^\}]*\}, Landroid/content/pm/PackageManager;->getApplicationInfo\(Ljava/lang/String;I\)Landroid/content/pm/ApplicationInfo;)',
            r'# Android Studio detection bypassed\n    return-void',
            "Android Studio detection - bypassed"
        ),
        (
            r'(const-string [pv]\d+, "com \.android\.chrome")[\s\S]*?(invoke-virtual \{[^\}]*\}, Landroid/content/pm/PackageManager;->getApplicationInfo\(Ljava/lang/String;I\)Landroid/content/pm/ApplicationInfo;)',
            r'# DevTools detection bypassed\n    return-void',
            "Chrome DevTools detection - bypassed"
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
                        
                        for pattern, replacement, description in debugger_patterns:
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
    
    print(f"\n{C.S} Debugger Detection Patches Applied {C.E} {C.OG}➸❥ {C.PN}{patched_count}\n{C_Line}\n")
    
    return patched_count > 0
