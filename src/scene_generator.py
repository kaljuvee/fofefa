#!/usr/bin/env python3
"""
Scene Generator for Fofefa Stories
Uses the media generation tools to create actual video scenes
"""

import os
import json
from pathlib import Path
from typing import List, Dict, Any

class FofefaSceneGenerator:
    def __init__(self, project_root: str):
        self.project_root = Path(project_root)
        self.assets_dir = self.project_root / "assets"
        self.output_dir = self.project_root / "output"
        
        # Character reference image
        self.character_image = str(self.assets_dir / "images" / "characters.png")
        
    def generate_scene_videos(self):
        """Generate actual video scenes using the media tools"""
        
        # Scene 1: Amazon River origin
        scene1_path = str(self.assets_dir / "videos" / "amazon_origin.mp4")
        scene1_prompt = "Serene Amazon River at golden hour, mystical atmosphere with soft glowing light reflecting on calm water, lush tropical vegetation, magical and dreamy ambiance where sleep spirits are born, cinematic lighting, peaceful and enchanting"
        
        # Scene 2: Cozy bedroom with plushies
        scene2_path = str(self.assets_dir / "videos" / "cozy_bedroom.mp4")
        scene2_prompt = "Cozy bedroom scene with soft warm lighting, comfortable bed with various cute plushies including white bears and sheep like in the reference image, peaceful sleeping atmosphere, gentle shadows, dreamy and comforting mood, bedtime story setting"
        
        # Scene 3: Gentle touches and affection
        scene3_path = str(self.assets_dir / "videos" / "gentle_touches.mp4")
        scene3_prompt = "Close-up of gentle hands making soft touching gestures, warm lighting, tender movements showing care and affection, peaceful and caring atmosphere, soft focus background, bedtime comfort"
        
        # Scene 4: Bububunny with cables
        scene4_path = str(self.assets_dir / "videos" / "bububunny_cables.mp4")
        scene4_prompt = "Cute small white bunny similar to the plushies in reference image, investigating colorful cables on the floor, curious expression, cozy home interior, soft natural lighting, playful and innocent mood, whimsical story atmosphere"
        
        # Scene 5: Meeting room sleepiness
        scene5_path = str(self.assets_dir / "videos" / "meeting_sleepy.mp4")
        scene5_prompt = "Corporate meeting room with people looking drowsy and sleepy, soft overhead lighting, cookies and tea on table, peaceful drowsy atmosphere, professional but relaxed setting, yawning and tired expressions"
        
        return [
            {"path": scene1_path, "prompt": scene1_prompt, "title": "Amazon Origin"},
            {"path": scene2_path, "prompt": scene2_prompt, "title": "Cozy Bedroom"},
            {"path": scene3_path, "prompt": scene3_prompt, "title": "Gentle Touches"},
            {"path": scene4_path, "prompt": scene4_prompt, "title": "Bububunny Adventures"},
            {"path": scene5_path, "prompt": scene5_prompt, "title": "Meeting Room Sleepiness"}
        ]
    
    def get_narration_scripts(self):
        """Get the narration scripts for each scene"""
        return [
            {
                "scene": "amazon_origin",
                "text": "In the mystical waters of the Amazon River, on a beautiful evening, the first Dudub@ came into being. These magical sleep helpers have one simple mission: to help people get the good rest they deserve."
            },
            {
                "scene": "cozy_bedroom", 
                "text": "The idea of plushies was born at the same time as the first Dudub@. While Dudub@s bring good sleep, plushies help maintain this peaceful slumber. There is a worldwide network of these gentle sleep guardians."
            },
            {
                "scene": "gentle_touches",
                "text": "A p@ can be done to every being - just put your thumb in your fist and wave gently. A b@ has even more gentleness, like a soft feather touch. The best b@s happen at bedtime, when you're warm and ready for sleep."
            },
            {
                "scene": "bububunny_cables",
                "text": "Bububunny was a curious little bunny who loved investigating cables around the house. After falling ill and recovering, she gained an extraordinary gift - the ability to remember everything perfectly."
            },
            {
                "scene": "meeting_sleepy",
                "text": "You can tell when Dudub@ has visited someone by their messy hair, like spaghetti that has fallen off the counter. In meeting rooms, Dudub@ moves invisibly, bringing peaceful drowsiness to tired listeners."
            }
        ]

def main():
    """Main function"""
    project_root = "/home/ubuntu/fofefa"
    generator = FofefaSceneGenerator(project_root)
    
    print("Fofefa Scene Generator")
    print("=" * 30)
    
    scenes = generator.generate_scene_videos()
    narrations = generator.get_narration_scripts()
    
    # Save scene data
    scene_data = {
        "scenes": scenes,
        "narrations": narrations,
        "character_reference": generator.character_image
    }
    
    output_file = generator.output_dir / "scene_data.json"
    with open(output_file, 'w') as f:
        json.dump(scene_data, f, indent=2)
    
    print(f"Scene data saved to: {output_file}")
    print(f"Ready for video generation!")

if __name__ == "__main__":
    main()

