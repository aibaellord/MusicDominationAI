#!/usr/bin/env python3
"""
Launch Checklist Validator
Validates that all requirements are met before launch.
"""

import sys
import subprocess
from pathlib import Path


class LaunchChecklist:
    """Validates launch readiness."""
    
    def __init__(self):
        self.checks = []
        self.failed_checks = []
    
    def check(self, name: str, condition: bool, message: str = ""):
        """Add a check."""
        self.checks.append({
            "name": name,
            "passed": condition,
            "message": message
        })
        if not condition:
            self.failed_checks.append(name)
    
    def run_all_checks(self) -> bool:
        """Run all checks and return True if all pass."""
        print("=" * 80)
        print("AURORAMAXIMUS DAW - LAUNCH CHECKLIST")
        print("=" * 80)
        print("")
        
        # Check 1: All tests passing
        print("Check 1: All tests passing...")
        try:
            result = subprocess.run(
                ["pytest", "tests/", "-v", "--tb=short"],
                capture_output=True,
                text=True
            )
            self.check(
                "All tests passing",
                result.returncode == 0,
                "Some tests failed" if result.returncode != 0 else ""
            )
        except Exception as e:
            self.check("All tests passing", False, f"Could not run tests: {e}")
        
        # Check 2: Documentation complete
        print("Check 2: Documentation complete...")
        required_docs = [
            "docs/USER_GUIDE_DESKTOP.md",
            "docs/USER_GUIDE_MOBILE.md",
            "docs/API_DOCUMENTATION.md",
            "docs/DEVELOPER_GUIDE.md",
            "docs/TROUBLESHOOTING.md"
        ]
        all_docs_exist = all(Path(doc).exists() for doc in required_docs)
        self.check("Documentation complete", all_docs_exist)
        
        # Check 3: Build scripts working
        print("Check 3: Build scripts present...")
        build_scripts = [
            "scripts/build_desktop.sh",
            "scripts/build_mobile.sh",
            "scripts/create_installer.sh"
        ]
        all_scripts_exist = all(Path(script).exists() for script in build_scripts)
        self.check("Build scripts present", all_scripts_exist)
        
        # Check 4: CI/CD pipeline configured
        print("Check 4: CI/CD pipeline configured...")
        cicd_files = [
            ".github/workflows/ci.yml",
            ".github/workflows/test.yml",
            ".github/workflows/build.yml"
        ]
        all_cicd_exist = all(Path(f).exists() for f in cicd_files)
        self.check("CI/CD pipeline configured", all_cicd_exist)
        
        # Check 5: Error handling implemented
        print("Check 5: Error handling implemented...")
        error_handling = Path("modules/error_handling/comprehensive_errors.py").exists()
        self.check("Error handling implemented", error_handling)
        
        # Check 6: Logging system implemented
        print("Check 6: Logging system implemented...")
        logging_system = Path("modules/logging/comprehensive_logging.py").exists()
        self.check("Logging system implemented", logging_system)
        
        # Check 7: Crash reporting implemented
        print("Check 7: Crash reporting implemented...")
        crash_reporting = Path("modules/crash_reporting/crash_reporter.py").exists()
        self.check("Crash reporting implemented", crash_reporting)
        
        # Check 8: Core components present
        print("Check 8: Core components present...")
        core_components = [
            "daw/core/audio_engine.cpp",
            "daw/core/adaptive_processor.cpp",
            "daw/processing/complete_automation_engine.cpp"
        ]
        all_components_exist = all(Path(c).exists() for c in core_components)
        self.check("Core components present", all_components_exist)
        
        # Check 9: Sound quality components present
        print("Check 9: Sound quality components present...")
        sq_components = [
            "dsp/sound_quality/unified_engine.py",
            "dsp/perceptual/synthesis_engine.py",
            "dsp/neural_physics/physics_engine.py"
        ]
        all_sq_exist = all(Path(c).exists() for c in sq_components)
        self.check("Sound quality components present", all_sq_exist)
        
        # Check 10: Device optimization present
        print("Check 10: Device optimization present...")
        device_opt = Path("daw/core/device_profiler.cpp").exists()
        self.check("Device optimization present", device_opt)
        
        # Print results
        print("")
        print("=" * 80)
        print("CHECK RESULTS")
        print("=" * 80)
        print("")
        
        for check in self.checks:
            status = "✓" if check["passed"] else "✗"
            print(f"{status} {check['name']}")
            if check["message"]:
                print(f"  {check['message']}")
        
        print("")
        if self.failed_checks:
            print(f"✗ {len(self.failed_checks)} checks failed:")
            for check in self.failed_checks:
                print(f"  - {check}")
            print("")
            print("⚠️  NOT READY FOR LAUNCH")
            return False
        else:
            print("✓ All checks passed!")
            print("")
            print("✅ READY FOR LAUNCH")
            return True


def main():
    """Main function."""
    checklist = LaunchChecklist()
    success = checklist.run_all_checks()
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()

