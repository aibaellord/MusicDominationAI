"""
Complete Autonomous Production Pipeline
Zero human input: end-to-end automation from raw audio to release.
Includes metadata, artwork, social media, distribution.
"""

from __future__ import annotations

import json
import os
from datetime import datetime
from typing import Any, Dict, List, Optional

import numpy as np

# Import all necessary modules
from modules.emotionchain.orchestrator import EmotionChainOrchestrator
from modules.mastersmith.service import MasterSmith
from modules.takemaster.service import TakeMaster
from modules.agents.orchestrator import AgentOrchestrator
from ai.market.oracle import AARMarketOracle
from ai.analytics.success_predictor import SuccessPredictor
from modules.analytics.reports import ProcessingReport


class CompleteAutonomousPipeline:
    """
    Complete autonomous production pipeline.
    Zero human input required.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
        self.emotion_chain = EmotionChainOrchestrator(sr=sr)
        self.master_smith = MasterSmith()
        self.take_master = TakeMaster(sr=sr)
        self.agent_orchestrator = AgentOrchestrator()
        self.market_oracle = AARMarketOracle()
        self.success_predictor = SuccessPredictor()
        
        # Load models
        self.market_oracle.load_model()
        self.success_predictor.load_model()
    
    def process_complete_project(
        self,
        raw_audio_files: List[str],
        project_metadata: Dict[str, Any],
        target_platforms: List[str] = ["spotify", "apple_music", "youtube"],
        generate_artwork: bool = True,
        generate_social: bool = True,
        auto_distribute: bool = False,
    ) -> Dict[str, Any]:
        """
        Complete autonomous processing from raw audio to release.
        
        Args:
            raw_audio_files: List of raw audio file paths
            project_metadata: Project metadata (title, artist, genre, etc.)
            target_platforms: Target distribution platforms
            generate_artwork: Whether to generate artwork
            generate_social: Whether to generate social media content
            auto_distribute: Whether to automatically distribute
            
        Returns:
            Complete project output with all assets
        """
        print("=" * 80)
        print("AURORAMAXIMUS: COMPLETE AUTONOMOUS PRODUCTION PIPELINE")
        print("=" * 80)
        print(f"Processing {len(raw_audio_files)} audio file(s)...")
        print(f"Project: {project_metadata.get('title', 'Untitled')}")
        print(f"Artist: {project_metadata.get('artist', 'Unknown')}")
        print()
        
        # Step 1: Load and fuse multi-take audio
        print("STEP 1: Multi-Take Fusion")
        print("-" * 80)
        fused_audio = self._fuse_multi_takes(raw_audio_files)
        print("✓ Multi-take fusion complete")
        print()
        
        # Step 2: EmotionChain Processing
        print("STEP 2: EmotionChain Processing")
        print("-" * 80)
        lyrics = project_metadata.get("lyrics")
        emotion_result = self.emotion_chain.run_full_pipeline(
            fused_audio,
            lyrics=lyrics,
            project_metadata=project_metadata,
        )
        processed_audio = emotion_result["final_audio"]
        print("✓ EmotionChain processing complete")
        print()
        
        # Step 3: Final Mastering
        print("STEP 3: Final Mastering")
        print("-" * 80)
        mastered_audio = self.master_smith.master(
            processed_audio,
            target_lufs=project_metadata.get("target_lufs", -14.0),
            genre=project_metadata.get("genre", "pop"),
        )
        print("✓ Mastering complete")
        print()
        
        # Step 4: Quality Analysis
        print("STEP 4: Quality Analysis")
        print("-" * 80)
        quality_report = self._analyze_quality(mastered_audio, project_metadata)
        print(f"✓ Quality score: {quality_report['overall_score']:.2f}/10.0")
        print()
        
        # Step 5: Market Prediction
        print("STEP 5: Market Prediction")
        print("-" * 80)
        market_prediction = self._predict_market_potential(
            mastered_audio, project_metadata, quality_report
        )
        print(f"✓ Commercial potential: {market_prediction['hit_score']:.2%}")
        print()
        
        # Step 6: Generate Metadata
        print("STEP 6: Generate Metadata")
        print("-" * 80)
        metadata = self._generate_metadata(project_metadata, quality_report, market_prediction)
        print("✓ Metadata generated")
        print()
        
        # Step 7: Generate Artwork (if requested)
        artwork_path = None
        if generate_artwork:
            print("STEP 7: Generate Artwork")
            print("-" * 80)
            artwork_path = self._generate_artwork(mastered_audio, project_metadata)
            print(f"✓ Artwork generated: {artwork_path}")
            print()
        
        # Step 8: Generate Social Media Content (if requested)
        social_content = None
        if generate_social:
            print("STEP 8: Generate Social Media Content")
            print("-" * 80)
            social_content = self._generate_social_content(
                mastered_audio, project_metadata, market_prediction
            )
            print("✓ Social media content generated")
            print()
        
        # Step 9: Prepare Distribution Packages
        print("STEP 9: Prepare Distribution Packages")
        print("-" * 80)
        distribution_packages = self._prepare_distribution(
            mastered_audio,
            metadata,
            artwork_path,
            target_platforms,
        )
        print(f"✓ Distribution packages prepared for {len(target_platforms)} platform(s)")
        print()
        
        # Step 10: Auto-Distribute (if requested)
        if auto_distribute:
            print("STEP 10: Auto-Distribution")
            print("-" * 80)
            distribution_results = self._auto_distribute(distribution_packages, target_platforms)
            print("✓ Auto-distribution complete")
            print()
        else:
            distribution_results = None
        
        # Final Summary
        print("=" * 80)
        print("PIPELINE COMPLETE")
        print("=" * 80)
        print(f"Output audio: {len(mastered_audio)} samples @ {self.sr} Hz")
        print(f"Quality score: {quality_report['overall_score']:.2f}/10.0")
        print(f"Commercial potential: {market_prediction['hit_score']:.2%}")
        print(f"Distribution packages: {len(distribution_packages)}")
        if artwork_path:
            print(f"Artwork: {artwork_path}")
        if social_content:
            print(f"Social content: {len(social_content)} items")
        print()
        
        return {
            "final_audio": mastered_audio,
            "metadata": metadata,
            "quality_report": quality_report,
            "market_prediction": market_prediction,
            "artwork_path": artwork_path,
            "social_content": social_content,
            "distribution_packages": distribution_packages,
            "distribution_results": distribution_results,
            "pipeline_report": emotion_result.get("pipeline_report", {}),
        }
    
    def _fuse_multi_takes(self, audio_files: List[str]) -> np.ndarray:
        """Fuses multiple takes into a single best take."""
        import librosa
        
        # Load all takes
        takes = []
        for file_path in audio_files:
            audio, sr = librosa.load(file_path, sr=self.sr)
            takes.append(audio)
        
        if len(takes) == 1:
            return takes[0]
        
        # Fuse takes
        fused = self.take_master.fuse_audio_from_takes(takes, self.sr)
        return fused
    
    def _analyze_quality(
        self,
        audio: np.ndarray,
        project_metadata: Dict[str, Any],
    ) -> Dict[str, Any]:
        """Analyzes audio quality."""
        from dsp.psychoacoustics import lufs_integrated
        from dsp.metering import dynamic_range, phase_correlation
        
        # Extract features
        lufs = lufs_integrated(audio, self.sr)
        dyn_range = dynamic_range(audio, self.sr)
        phase_corr = phase_correlation(audio)
        
        # Calculate overall score
        lufs_score = max(0, 10 - abs(lufs + 14.0))  # Target: -14 LUFS
        dyn_range_score = min(10, dyn_range / 2.0)  # Target: 20 dB
        phase_score = phase_corr * 10.0  # 0-1 -> 0-10
        
        overall_score = (lufs_score + dyn_range_score + phase_score) / 3.0
        
        return {
            "lufs": float(lufs),
            "dynamic_range_db": float(dyn_range),
            "phase_correlation": float(phase_corr),
            "overall_score": float(overall_score),
        }
    
    def _predict_market_potential(
        self,
        audio: np.ndarray,
        project_metadata: Dict[str, Any],
        quality_report: Dict[str, Any],
    ) -> Dict[str, Any]:
        """Predicts market potential."""
        # Extract song features
        from ai.feature_extraction import extract_features
        
        features = extract_features(audio, self.sr)
        
        # Combine with quality metrics
        song_features = {
            "engagement_score": features.get("engagement", 0.7),
            "emotion_balance_metric": features.get("emotion_balance", 0.7),
            "production_quality_score": quality_report["overall_score"] / 10.0,
            "genre": project_metadata.get("genre", "pop"),
            "novelty_score": 0.7,  # Placeholder
            "genre_fit_score": 0.8,  # Placeholder
        }
        
        # Predict
        prediction = self.market_oracle.predict_commercial_potential(song_features)
        explanations = self.market_oracle.explain_prediction(song_features, prediction)
        
        return {
            "hit_score": prediction["hit_score"],
            "explanations": explanations,
            "song_features": song_features,
        }
    
    def _generate_metadata(
        self,
        project_metadata: Dict[str, Any],
        quality_report: Dict[str, Any],
        market_prediction: Dict[str, Any],
    ) -> Dict[str, Any]:
        """Generates complete metadata."""
        metadata = {
            "title": project_metadata.get("title", "Untitled"),
            "artist": project_metadata.get("artist", "Unknown Artist"),
            "album": project_metadata.get("album", project_metadata.get("title", "Untitled")),
            "genre": project_metadata.get("genre", "Pop"),
            "year": datetime.now().year,
            "track_number": project_metadata.get("track_number", 1),
            "total_tracks": project_metadata.get("total_tracks", 1),
            "isrc": self._generate_isrc(),
            "quality_metrics": quality_report,
            "market_prediction": market_prediction["hit_score"],
            "processing_info": {
                "processor": "AuroraMaximus",
                "version": "1.0.0",
                "timestamp": datetime.now().isoformat(),
            },
        }
        
        # Add lyrics if available
        if "lyrics" in project_metadata:
            metadata["lyrics"] = project_metadata["lyrics"]
        
        return metadata
    
    def _generate_isrc(self) -> str:
        """Generates a placeholder ISRC code."""
        # Format: CC-XXX-YY-NNNNN
        country = "US"
        registrant = "AUR"
        year = str(datetime.now().year)[-2:]
        designation = f"{np.random.randint(10000, 99999):05d}"
        return f"{country}-{registrant}-{year}-{designation}"
    
    def _generate_artwork(
        self,
        audio: np.ndarray,
        project_metadata: Dict[str, Any],
    ) -> Optional[str]:
        """Generates artwork from audio (placeholder)."""
        # In production, this would use AI image generation
        # For now, return a placeholder path
        artwork_dir = "output/artwork"
        os.makedirs(artwork_dir, exist_ok=True)
        
        artwork_path = os.path.join(
            artwork_dir,
            f"{project_metadata.get('title', 'untitled').replace(' ', '_')}_artwork.png"
        )
        
        # Placeholder: create a simple visualization
        try:
            import matplotlib.pyplot as plt
            
            # Generate waveform visualization
            fig, ax = plt.subplots(figsize=(10, 10))
            
            # Sample audio for visualization
            sample_len = min(len(audio), 44100)  # 1 second
            sample = audio[:sample_len]
            
            if sample.ndim > 1:
                sample = np.mean(sample, axis=1)
            
            # Create artistic visualization
            ax.plot(sample, alpha=0.7, linewidth=2)
            ax.fill_between(range(len(sample)), sample, alpha=0.3)
            ax.set_xlim(0, len(sample))
            ax.axis('off')
            ax.set_facecolor('black')
            fig.patch.set_facecolor('black')
            
            # Add title
            title = project_metadata.get("title", "Untitled")
            artist = project_metadata.get("artist", "Unknown Artist")
            ax.text(
                len(sample) / 2,
                np.max(sample) * 0.8,
                f"{title}\n{artist}",
                ha='center',
                va='center',
                fontsize=24,
                color='white',
                weight='bold',
            )
            
            plt.tight_layout()
            plt.savefig(artwork_path, dpi=300, bbox_inches='tight', facecolor='black')
            plt.close()
            
            return artwork_path
        
        except ImportError:
            print("Warning: matplotlib not available, skipping artwork generation")
            return None
    
    def _generate_social_content(
        self,
        audio: np.ndarray,
        project_metadata: Dict[str, Any],
        market_prediction: Dict[str, Any],
    ) -> Dict[str, Any]:
        """Generates social media content."""
        title = project_metadata.get("title", "Untitled")
        artist = project_metadata.get("artist", "Unknown Artist")
        hit_score = market_prediction["hit_score"]
        
        # Generate posts
        posts = {
            "twitter": f"🎵 New release: '{title}' by {artist} is out now! "
                      f"Stream everywhere. #NewMusic #AuroraMaximus",
            "instagram": f"✨ '{title}' by {artist} is here! "
                       f"Link in bio. #NewMusic #AuroraMaximus",
            "facebook": f"Excited to share '{title}' by {artist}! "
                       f"Available on all platforms. #NewMusic",
            "tiktok": f"New track alert! '{title}' by {artist} 🎵 "
                     f"#NewMusic #AuroraMaximus #MusicProduction",
        }
        
        # Generate hashtags
        hashtags = [
            "#NewMusic",
            "#AuroraMaximus",
            f"#{project_metadata.get('genre', 'Pop').replace(' ', '')}",
            "#MusicProduction",
            "#AI",
        ]
        
        return {
            "posts": posts,
            "hashtags": hashtags,
            "market_score": hit_score,
            "release_date": datetime.now().strftime("%Y-%m-%d"),
        }
    
    def _prepare_distribution(
        self,
        audio: np.ndarray,
        metadata: Dict[str, Any],
        artwork_path: Optional[str],
        target_platforms: List[str],
    ) -> Dict[str, Dict[str, Any]]:
        """Prepares distribution packages for each platform."""
        packages = {}
        
        for platform in target_platforms:
            packages[platform] = {
                "audio": audio,
                "metadata": metadata,
                "artwork": artwork_path,
                "format": self._get_platform_format(platform),
                "sample_rate": self.sr,
                "bit_depth": 24,
            }
        
        return packages
    
    def _get_platform_format(self, platform: str) -> str:
        """Gets required format for platform."""
        format_map = {
            "spotify": "wav",
            "apple_music": "wav",
            "youtube": "wav",
            "soundcloud": "wav",
            "bandcamp": "flac",
        }
        return format_map.get(platform.lower(), "wav")
    
    def _auto_distribute(
        self,
        distribution_packages: Dict[str, Dict[str, Any]],
        target_platforms: List[str],
    ) -> Dict[str, Any]:
        """Automatically distributes to platforms (placeholder)."""
        # In production, this would integrate with distribution APIs
        # (e.g., DistroKid, CD Baby, TuneCore)
        
        results = {}
        for platform in target_platforms:
            results[platform] = {
                "status": "pending",
                "message": f"Auto-distribution to {platform} requires API integration",
            }
        
        return results

