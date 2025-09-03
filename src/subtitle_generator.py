#!/usr/bin/env python3
"""
Subtitle Generator for Fofefa Stories
Creates SRT subtitle files for the narrations
"""

import os
from pathlib import Path
from typing import List, Dict, Any

class FofefaSubtitleGenerator:
    def __init__(self, project_root: str):
        self.project_root = Path(project_root)
        self.assets_dir = self.project_root / "assets"
        self.subtitles_dir = self.assets_dir / "subtitles"
        self.subtitles_dir.mkdir(exist_ok=True)
        
    def create_subtitle_file(self, filename: str, text: str, duration: int = 10) -> str:
        """Create an SRT subtitle file"""
        subtitle_path = self.subtitles_dir / f"{filename}.srt"
        
        # Split text into reasonable chunks for subtitles
        sentences = text.split('. ')
        subtitle_entries = []
        
        time_per_sentence = duration / len(sentences)
        current_time = 0
        
        for i, sentence in enumerate(sentences):
            if sentence and not sentence.endswith('.'):
                sentence += '.'
            
            start_time = self._format_time(current_time)
            end_time = self._format_time(current_time + time_per_sentence)
            
            subtitle_entries.append(f"{i + 1}")
            subtitle_entries.append(f"{start_time} --> {end_time}")
            subtitle_entries.append(sentence.strip())
            subtitle_entries.append("")  # Empty line between entries
            
            current_time += time_per_sentence
        
        # Write to file
        with open(subtitle_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(subtitle_entries))
        
        return str(subtitle_path)
    
    def _format_time(self, seconds: float) -> str:
        """Format time in SRT format (HH:MM:SS,mmm)"""
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        millisecs = int((seconds % 1) * 1000)
        
        return f"{hours:02d}:{minutes:02d}:{secs:02d},{millisecs:03d}"
    
    def generate_all_subtitles(self):
        """Generate subtitle files for all narrations"""
        narrations = [
            {
                "filename": "amazon_origin",
                "text": "In the mystical waters of the Amazon River, on a beautiful evening, the first Dudub@ came into being. These magical sleep helpers have one simple mission: to help people get the good rest they deserve.",
                "duration": 12
            },
            {
                "filename": "cozy_bedroom",
                "text": "The idea of plushies was born at the same time as the first Dudub@. While Dudub@s bring good sleep, plushies help maintain this peaceful slumber. There is a worldwide network of these gentle sleep guardians.",
                "duration": 14
            },
            {
                "filename": "gentle_touches",
                "text": "A p@ can be done to every being - just put your thumb in your fist and wave gently. A b@ has even more gentleness, like a soft feather touch. The best b@s happen at bedtime, when you're warm and ready for sleep.",
                "duration": 16
            },
            {
                "filename": "bububunny_cables",
                "text": "Bububunny was a curious little bunny who loved investigating cables around the house. After falling ill and recovering, she gained an extraordinary gift - the ability to remember everything perfectly.",
                "duration": 13
            },
            {
                "filename": "meeting_sleepy",
                "text": "You can tell when Dudub@ has visited someone by their messy hair, like spaghetti that has fallen off the counter. In meeting rooms, Dudub@ moves invisibly, bringing peaceful drowsiness to tired listeners.",
                "duration": 15
            }
        ]
        
        subtitle_files = []
        for narration in narrations:
            subtitle_file = self.create_subtitle_file(
                narration["filename"],
                narration["text"],
                narration["duration"]
            )
            subtitle_files.append(subtitle_file)
            print(f"Created subtitle file: {subtitle_file}")
        
        return subtitle_files

def main():
    """Main function"""
    project_root = "/home/ubuntu/fofefa"
    generator = FofefaSubtitleGenerator(project_root)
    
    print("Fofefa Subtitle Generator")
    print("=" * 30)
    
    subtitle_files = generator.generate_all_subtitles()
    
    print(f"\nGenerated {len(subtitle_files)} subtitle files:")
    for file in subtitle_files:
        print(f"  - {file}")

if __name__ == "__main__":
    main()

