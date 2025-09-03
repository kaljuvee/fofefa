#!/usr/bin/env python3
"""
Video Combiner for Fofefa Stories
Combines generated videos with narration audio and subtitles
"""

import os
import subprocess
from pathlib import Path
from typing import List, Dict, Any

class FofefaVideoCombiner:
    def __init__(self, project_root: str):
        self.project_root = Path(project_root)
        self.assets_dir = self.project_root / "assets"
        self.output_dir = self.project_root / "output"
        
    def combine_video_audio_subtitles(self, video_file: str, audio_file: str, subtitle_file: str, output_file: str):
        """Combine video, audio, and subtitles using ffmpeg"""
        
        # Check if input files exist
        if not os.path.exists(video_file):
            print(f"Warning: Video file not found: {video_file}")
            return False
        if not os.path.exists(audio_file):
            print(f"Warning: Audio file not found: {audio_file}")
            return False
        if not os.path.exists(subtitle_file):
            print(f"Warning: Subtitle file not found: {subtitle_file}")
            return False
        
        # FFmpeg command to combine video, audio, and burn-in subtitles
        cmd = [
            'ffmpeg', '-y',  # -y to overwrite output files
            '-i', video_file,  # Input video
            '-i', audio_file,  # Input audio
            '-vf', f'subtitles={subtitle_file}',  # Burn-in subtitles
            '-c:v', 'libx264',  # Video codec
            '-c:a', 'aac',  # Audio codec
            '-shortest',  # End when shortest input ends
            output_file
        ]
        
        try:
            print(f"Combining: {os.path.basename(video_file)} + {os.path.basename(audio_file)} + subtitles")
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            print(f"Successfully created: {output_file}")
            return True
        except subprocess.CalledProcessError as e:
            print(f"Error combining video: {e}")
            print(f"FFmpeg stderr: {e.stderr}")
            return False
        except FileNotFoundError:
            print("Error: ffmpeg not found. Please install ffmpeg.")
            return False
    
    def create_all_combined_videos(self):
        """Create all combined videos with audio and subtitles"""
        
        scenes = [
            {
                "name": "amazon_origin",
                "title": "Amazon River Origin",
                "video": str(self.assets_dir / "videos" / "amazon_origin.mp4"),
                "audio": str(self.assets_dir / "audio" / "amazon_origin_narration.wav"),
                "subtitle": str(self.assets_dir / "subtitles" / "amazon_origin.srt"),
                "output": str(self.output_dir / "01_amazon_origin_complete.mp4")
            },
            {
                "name": "cozy_bedroom",
                "title": "Cozy Bedroom with Plushies",
                "video": str(self.assets_dir / "videos" / "cozy_bedroom.mp4"),
                "audio": str(self.assets_dir / "audio" / "cozy_bedroom_narration.wav"),
                "subtitle": str(self.assets_dir / "subtitles" / "cozy_bedroom.srt"),
                "output": str(self.output_dir / "02_cozy_bedroom_complete.mp4")
            },
            {
                "name": "gentle_touches",
                "title": "Gentle Touches and Affection",
                "video": str(self.assets_dir / "videos" / "gentle_touches.mp4"),
                "audio": str(self.assets_dir / "audio" / "gentle_touches_narration.wav"),
                "subtitle": str(self.assets_dir / "subtitles" / "gentle_touches.srt"),
                "output": str(self.output_dir / "03_gentle_touches_complete.mp4")
            },
            {
                "name": "bububunny_cables",
                "title": "Bububunny's Cable Adventures",
                "video": str(self.assets_dir / "videos" / "bububunny_cables.mp4"),
                "audio": str(self.assets_dir / "audio" / "bububunny_cables_narration.wav"),
                "subtitle": str(self.assets_dir / "subtitles" / "bububunny_cables.srt"),
                "output": str(self.output_dir / "04_bububunny_cables_complete.mp4")
            },
            {
                "name": "meeting_sleepy",
                "title": "Meeting Room Sleepiness",
                "video": str(self.assets_dir / "videos" / "meeting_sleepy.mp4"),
                "audio": str(self.assets_dir / "audio" / "meeting_sleepy_narration.wav"),
                "subtitle": str(self.assets_dir / "subtitles" / "meeting_sleepy.srt"),
                "output": str(self.output_dir / "05_meeting_sleepy_complete.mp4")
            }
        ]
        
        successful_videos = []
        
        for scene in scenes:
            print(f"\nProcessing: {scene['title']}")
            success = self.combine_video_audio_subtitles(
                scene['video'],
                scene['audio'],
                scene['subtitle'],
                scene['output']
            )
            
            if success:
                successful_videos.append(scene['output'])
        
        return successful_videos
    
    def create_master_video(self, video_files: List[str], output_file: str):
        """Combine all scene videos into one master video"""
        
        if not video_files:
            print("No video files to combine")
            return False
        
        # Create a temporary file list for ffmpeg
        filelist_path = self.output_dir / "video_list.txt"
        with open(filelist_path, 'w') as f:
            for video_file in video_files:
                f.write(f"file '{video_file}'\n")
        
        # FFmpeg command to concatenate videos
        cmd = [
            'ffmpeg', '-y',
            '-f', 'concat',
            '-safe', '0',
            '-i', str(filelist_path),
            '-c', 'copy',
            output_file
        ]
        
        try:
            print(f"\nCreating master video: {output_file}")
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            print(f"Successfully created master video: {output_file}")
            
            # Clean up temporary file
            filelist_path.unlink()
            return True
        except subprocess.CalledProcessError as e:
            print(f"Error creating master video: {e}")
            print(f"FFmpeg stderr: {e.stderr}")
            return False

def main():
    """Main function"""
    project_root = "/home/ubuntu/fofefa"
    combiner = FofefaVideoCombiner(project_root)
    
    print("Fofefa Video Combiner")
    print("=" * 30)
    
    # Create individual combined videos
    combined_videos = combiner.create_all_combined_videos()
    
    if combined_videos:
        print(f"\nSuccessfully created {len(combined_videos)} combined videos:")
        for video in combined_videos:
            print(f"  - {video}")
        
        # Create master video
        master_video = str(combiner.output_dir / "fofefa_complete_story.mp4")
        combiner.create_master_video(combined_videos, master_video)
    else:
        print("No videos were successfully created.")

if __name__ == "__main__":
    main()

