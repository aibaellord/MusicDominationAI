#!/usr/bin/env python3
"""
System Validation Script
Validates all components are properly integrated and functional.
"""

import sys
from pathlib import Path

# Add project root
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))


def validate_imports():
    """Validate all critical imports."""
    print("=" * 60)
    print("VALIDATING IMPORTS")
    print("=" * 60)
    
    imports = [
        ("dsp.sound_quality.maximum_enhancement_engine", "MaximumEnhancementEngine"),
        ("modules.integration.maximum_quality_orchestrator", "MaximumQualityOrchestrator"),
        ("dsp.realtime.maximum_realtime_engine", "RealTimeMaximumQualityEngine"),
        ("modules.processing.batch_processor", "AdvancedBatchProcessor"),
        ("modules.monitoring.advanced_metrics", "AdvancedMetricsCollector"),
        ("modules.analytics.quality_analytics", "QualityAnalytics"),
        ("modules.configuration.advanced_config", "ConfigurationManager"),
        ("modules.security.advanced_security", "AdvancedSecurity"),
        ("modules.learning.user_preference_learner", "UserPreferenceLearner"),
        ("modules.video.audio_extractor", "VideoAudioExtractor"),
        ("modules.video.platform_optimizer", "VideoPlatformOptimizer"),
        ("modules.ab_testing.advanced_framework", "AdvancedABTestingFramework"),
        ("modules.collaboration.real_time_editing", "RealTimeCollaborativeEditor"),
        ("modules.export.distribution_automation", "DistributionAutomation"),
    ]
    
    results = {}
    
    for module_name, class_name in imports:
        try:
            module = __import__(module_name, fromlist=[class_name])
            cls = getattr(module, class_name)
            results[module_name] = {"status": "✅", "class": class_name}
            print(f"✅ {module_name}.{class_name}")
        except Exception as e:
            results[module_name] = {"status": "❌", "error": str(e)}
            print(f"❌ {module_name}.{class_name}: {e}")
    
    return results


def validate_file_structure():
    """Validate file structure."""
    print("\n" + "=" * 60)
    print("VALIDATING FILE STRUCTURE")
    print("=" * 60)
    
    required_files = [
        "dsp/sound_quality/maximum_enhancement_engine.py",
        "modules/integration/maximum_quality_orchestrator.py",
        "dsp/realtime/maximum_realtime_engine.py",
        "modules/error_handling/comprehensive_recovery.py",
        "modules/security/input_validation.py",
        "modules/video/audio_extractor.py",
        "mobile/ios/AuroraMaximusApp.swift",
        "mobile/android/app/src/main/java/com/auroramaximus/MainActivity.kt",
        "tests/comprehensive/test_all_features.py",
        "docs/API_COMPLETE.md",
        "website/index.html",
    ]
    
    results = {}
    
    for file_path in required_files:
        full_path = project_root / file_path
        if full_path.exists():
            results[file_path] = {"status": "✅"}
            print(f"✅ {file_path}")
        else:
            results[file_path] = {"status": "❌", "error": "File not found"}
            print(f"❌ {file_path}: Not found")
    
    return results


def validate_documentation():
    """Validate documentation completeness."""
    print("\n" + "=" * 60)
    print("VALIDATING DOCUMENTATION")
    print("=" * 60)
    
    docs = [
        "docs/API_COMPLETE.md",
        "docs/tutorials/getting_started.md",
        "docs/tutorials/advanced_usage.md",
        "docs/DEVELOPER_GUIDE_COMPLETE.md",
        "README.md",
    ]
    
    results = {}
    
    for doc_path in docs:
        full_path = project_root / doc_path
        if full_path.exists():
            content = full_path.read_text()
            word_count = len(content.split())
            results[doc_path] = {
                "status": "✅",
                "word_count": word_count,
            }
            print(f"✅ {doc_path} ({word_count} words)")
        else:
            results[doc_path] = {"status": "❌", "error": "File not found"}
            print(f"❌ {doc_path}: Not found")
    
    return results


def main():
    """Run all validations."""
    print("\n" + "=" * 60)
    print("AURORAMAXIMUS SYSTEM VALIDATION")
    print("=" * 60)
    
    all_results = {}
    
    # Validate imports
    all_results["imports"] = validate_imports()
    
    # Validate file structure
    all_results["file_structure"] = validate_file_structure()
    
    # Validate documentation
    all_results["documentation"] = validate_documentation()
    
    # Summary
    print("\n" + "=" * 60)
    print("VALIDATION SUMMARY")
    print("=" * 60)
    
    import_success = sum(1 for r in all_results["imports"].values() if r["status"] == "✅")
    import_total = len(all_results["imports"])
    
    file_success = sum(1 for r in all_results["file_structure"].values() if r["status"] == "✅")
    file_total = len(all_results["file_structure"])
    
    doc_success = sum(1 for r in all_results["documentation"].values() if r["status"] == "✅")
    doc_total = len(all_results["documentation"])
    
    print(f"\nImports: {import_success}/{import_total} successful")
    print(f"Files: {file_success}/{file_total} found")
    print(f"Documentation: {doc_success}/{doc_total} complete")
    
    total_success = import_success + file_success + doc_success
    total_items = import_total + file_total + doc_total
    
    print(f"\nOverall: {total_success}/{total_items} ({100*total_success/total_items:.1f}%)")
    
    if total_success == total_items:
        print("\n✅ SYSTEM VALIDATION PASSED")
    else:
        print("\n⚠️  SYSTEM VALIDATION HAS ISSUES - Review above")
    
    return all_results


if __name__ == "__main__":
    main()








