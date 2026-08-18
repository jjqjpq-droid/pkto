from ..ANSI_COLORS import ANSI; C = ANSI()
from ..MODULES import IMPORT; M = IMPORT()

from .Files_Check import FileCheck;

F = FileCheck(); F.Set_Path(); F.isEmulator()

C_Line = f"{C.CC}{'_' * 61}"

SUGGEST = (
    f"{C_Line}\n\n"
    f"\n{C.SUGGEST} Try With APKEditor, Flag {C.OG}-a"
    f"\n     |\n     └──── {C.CC}~ Ex. {C.G}$ {C.OG}ApkPatcher {C.Y}{' '.join(M.sys.argv[1:])} {C.OG}-a\n"
)


# ---------------- Decompile APK ----------------
def Decompile_Apk(apk_path, decompile_dir, isEmulator, isAPKEditor, isAES, isAlgorithm, isPine_Hook, Package_Name):

    APKTool_Path = F.APKTool_Path_E if isEmulator else F.APKTool_Path

    AA = f"{'APKEditor' if isAPKEditor else 'APKTool'}"

    print(
        f"\n{C_Line}\n\n"
        f"\n{C.X}{C.C} Decompile APK with {AA}..."
    )

    if isAPKEditor:
        cmd = ["java", "-jar", F.APKEditor_Path, "d", "-i", apk_path, "-o", decompile_dir, "-f", "-no-dex-debug", "-dex-lib", "jf"]

        if isPine_Hook:
            cmd += ["-dex"]

        print(
            f"{C.G}  |\n  └──── {C.CC}Decompiling ~{C.G}$ java -jar {M.os.path.basename(F.APKEditor_Path)} d -i {apk_path} -o {M.os.path.basename(decompile_dir)} -f -no-dex-debug -dex-lib jf\n"
            f"\n{C_Line}{C.G}\n"
        )

    else:
        cmd = ["java", "-jar", APKTool_Path, "d", apk_path, "-o", decompile_dir, "-p", decompile_dir, "-f"]

        if isAES or isAlgorithm:
            cmd += ["--no-debug-info"]

        if isPine_Hook:
            cmd += ["-s"]

        print(
            f"{C.G}  |\n  └──── {C.CC}Decompiling ~{C.G}$ java -jar {M.os.path.basename(APKTool_Path)} d {apk_path} -o {M.os.path.basename(decompile_dir)} -f\n"
            f"\n{C_Line}{C.G}\n"
        )

    try:
        M.subprocess.run(cmd, check=True)

        print(
            f"\n{C.X}{C.C} Decompile Successful {C.G} ✔\n"
            f"\n{C_Line}\n\n"
        )

    except M.subprocess.CalledProcessError:
        M.shutil.rmtree(decompile_dir)

        print(f"\n{C.ERROR} Decompile {Package_Name}.apk Failed with {AA}  ✘\n")

        if not isAPKEditor:
            print(SUGGEST)

        exit(1)


# ============== Fix AAPT2 Resource Issues ==============
def Fix_AAPT2_Resources(decompile_dir):
    """
    Fix common AAPT2 resource compilation errors
    """
    res_dir = M.os.path.join(decompile_dir, "res")
    
    if not M.os.path.exists(res_dir):
        return True
    
    try:
        # Remove potentially problematic resource files
        problematic_extensions = ['.9.png.bak', '.webp.bak', '.aapt2.txt']
        
        for root, dirs, files in M.os.walk(res_dir):
            for file in files:
                if any(file.endswith(ext) for ext in problematic_extensions):
                    try:
                        file_path = M.os.path.join(root, file)
                        M.os.remove(file_path)
                        print(f"{C.S} Removed {C.E} {C.OG}➸ {C.G}{file}{C.C}")
                    except Exception:
                        pass
        
        # Check for corrupted 9-patch images
        for root, dirs, files in M.os.walk(res_dir):
            for file in files:
                if file.endswith('.9.png'):
                    try:
                        file_path = M.os.path.join(root, file)
                        file_size = M.os.path.getsize(file_path)
                        # Skip files that are suspiciously small (corrupted)
                        if file_size < 1024:
                            M.os.remove(file_path)
                            print(f"{C.S} Removed corrupted {C.E} {C.OG}➸ {C.G}{file}{C.C}")
                    except Exception:
                        pass
        
        return True
    
    except Exception as e:
        print(f"{C.WARN} Could not fix AAPT2 resources: {e}")
        return False


# ============== Recompile with Fallback Mechanism ==============
def Recompile_Apk(decompile_dir, apk_path, build_dir, isEmulator, isAPKEditor, Package_Name, aapt_fallback=False):

    APKTool_Path = F.APKTool_Path_E if isEmulator else F.APKTool_Path

    AA = f"{'APKEditor' if isAPKEditor else 'APKTool'}"

    print(
        f"{C_Line}\n\n"
        f"\n{C.X}{C.C} Recompile APK with {AA}..."
    )

    if isAPKEditor:
        cmd = ["java", "-jar", F.APKEditor_Path, "b", "-i", decompile_dir, "-o", build_dir, "-f", "-dex-lib", "jf"]

        print(
            f"{C.G}  |\n  └──── {C.CC}Recompiling ~{C.G}$ java -jar {M.os.path.basename(F.APKEditor_Path)} b -i {M.os.path.basename(decompile_dir)} -o {M.os.path.basename(build_dir)} -f -dex-lib jf\n"
            f"\n{C_Line}{C.G}\n"
        )

    else:
        original_directory = M.os.path.join(decompile_dir, "original")

        for item in M.os.listdir(original_directory):
            if item != "META-INF":

                item_path = M.os.path.join(original_directory, item)

                if M.os.path.isdir(item_path):
                    M.shutil.rmtree(item_path)
                else:
                    M.os.remove(item_path)

        cmd = ["java", "-jar", APKTool_Path, "b", decompile_dir, "-o", build_dir, "-p", decompile_dir, "-f", "--copy-original"]

        print(
            f"{C.G}  |\n  └──── {C.CC}Recompiling ~{C.G}$ java -jar {M.os.path.basename(APKTool_Path)} b {M.os.path.basename(decompile_dir)} -o {M.os.path.basename(build_dir)} -f --copy-original\n"
            f"\n{C_Line}{C.G}\n"
        )

    # ============== Attempt 1: Normal Recompilation ==============
    try:
        result = M.subprocess.run(cmd, check=True, capture_output=True, text=True)
        print(
            f"\n{C.X}{C.C} Recompile Successful {C.G} ✔\n"
            f"\n{C_Line}\n"
        )

    except M.subprocess.CalledProcessError as e:
        print(f"\n{C.WARN} Recompilation attempt 1 failed: AAPT2 Error\n")
        stderr_text = (e.stderr or '') + (e.stdout or '')
        if stderr_text:
            print(f"{C.INFO} AAPT2 error log: {stderr_text.strip()[:500]}\n")

        # ============== Attempt 2: Fix Resources & Retry ==============
        if not isAPKEditor:
            print(f"{C.X}{C.C} Attempting to fix AAPT2 resource issues...")
            if aapt_fallback or Fix_AAPT2_Resources(decompile_dir):
                try:
                    result = M.subprocess.run(cmd, check=True, capture_output=True, text=True)
                    print(
                        f"\n{C.X}{C.C} Recompile Successful (After Fix) {C.G} ✔\n"
                        f"\n{C_Line}\n"
                    )

                except M.subprocess.CalledProcessError as e2:
                    print(f"\n{C.WARN} Recompilation attempt 2 failed: Trying alternative method...\n")

                    # ============== Attempt 3: Skip Resource Compilation ==============
                    try:
                        cmd_skip_res = ["java", "-jar", APKTool_Path, "b", decompile_dir, "-o", build_dir, "-p", decompile_dir, "-f", "--copy-original", "--no-res"]
                        result = M.subprocess.run(cmd_skip_res, check=True, capture_output=True, text=True)
                        print(
                            f"\n{C.X}{C.C} Recompile Successful (Resource Skip Mode) {C.G} ✔\n"
                            f"\n{C_Line}\n"
                        )

                    except M.subprocess.CalledProcessError as e3:
                        print(f"\n{C.ERROR} All recompilation attempts failed  ✘\n")
                        print(f"\n{C.INFO} AAPT2 Error Details:\n{(e3.stderr or e3.stdout or str(e3)).strip()}\n")
                        print(SUGGEST)
                        print(f"\n{C.WARN} Try these solutions:\n")
                        print(f"  1. Use {C.OG}-a{C.C} flag (APKEditor instead of APKTool)")
                        print(f"  2. Check if resources directory (/res) is corrupted")
                        print(f"  3. Use {C.OG}--aapt-fallback{C.C} or {C.OG}--auto-security{C.C}")
                        print(f"  4. Update APKTool/APKEditor to latest version")
                        print(f"  5. Ensure no special characters in file/folder names\n")
                        exit(1)
            else:
                print(f"\n{C.ERROR} Recompile {Package_Name}.apk Failed with {AA}...  ✘\n")
                print(SUGGEST)
                exit(1)
        else:
            print(f"\n{C.ERROR} Recompile {Package_Name}.apk Failed with {AA}...  ✘\n")
            print(SUGGEST)
            exit(1)

    if M.os.path.exists(build_dir):
        print(
            f"\n{C.S} APK Created {C.E} {C.OG}➸❥ {C.Y}{build_dir} {C.G} ✔\n"
            f"\n{C_Line}\n"
        )

    M.shutil.rmtree(decompile_dir)


# ---------------- FixSigBlock ----------------
def FixSigBlock(decompile_dir, apk_path, build_dir, rebuild_dir):

    M.os.rename(build_dir, rebuild_dir)

    sig_dir = decompile_dir.replace('_decompiled', '_SigBlock')

    for operation in ["d", "b"]:
        cmd = ["java", "-jar", F.APKEditor_Path, operation, "-t", "sig", "-i", (apk_path if operation == "d" else rebuild_dir), "-f", "-sig", sig_dir]

        if operation == "b":
            cmd.extend(["-o", build_dir])

        M.subprocess.run(cmd, check=True, text=True, capture_output=True)

    M.shutil.rmtree(sig_dir)

    M.os.remove(rebuild_dir)


# ---------------- Sign APK ----------------
def Sign_APK(build_dir):

    cmd = ["java", "-jar", F.Sign_Jar, "-a", build_dir, "--overwrite"]

    print(f"\n{C.X}{C.C} Signing APK...")

    print(
        f"{C.G}  |\n  └──── {C.CC}Signing ~{C.G}$ java -jar {M.os.path.basename(F.Sign_Jar)} -a {build_dir} --overwrite\n"
        f"\n{C_Line}{C.G}\n"
    )

    try:
        M.subprocess.run(cmd, check=True)

        print(f"\n{C.X}{C.C} Sign Successful {C.G} ✔\n")

        idsig_file = build_dir + ".idsig"

        if M.os.path.exists(idsig_file):
            M.os.remove(idsig_file)

        print(f'{C_Line}\n\n')

    except M.subprocess.CalledProcessError:
        exit(f"\n{C.ERROR} Sign Failed !  ✘\n")