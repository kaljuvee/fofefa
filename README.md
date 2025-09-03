# Fofefa Video Stories

This project automatically generates simple video stories with voice-over and subtitles based on the Fofefa stories and characters. It uses AI-powered tools for video and speech generation to bring the whimsical world of Fofefa to life.

## Project Structure

- `src/`: Contains the Python scripts for video generation, scene creation, subtitle generation, and video combining.
- `assets/`: Stores all the media assets, including images, audio, videos, and subtitles.
- `stories/`: Contains the original Fofefa story text.
- `output/`: The destination for the final generated video files.
- `requirements.txt`: A list of Python dependencies for the project.

## How to Use

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/kaljuvee/fofefa.git
    cd fofefa
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the video generation pipeline:**
    ```bash
    python3 src/video_combiner.py
    ```

4.  **Find the final videos:**
    The complete video stories will be available in the `output/` directory.

## Next Steps

- **Improve Video Quality:** Experiment with more detailed prompts and different video generation models to enhance the visual quality of the scenes.
- **Dynamic Story Parsing:** Implement a more advanced story parser that can automatically extract scenes, characters, and dialogue from the text.
- **Character Animation:** Explore techniques for animating the plushie characters to make the stories more engaging.
- **Interactive Storytelling:** Develop a web-based application where users can choose different story paths and create their own Fofefa adventures.
- **Localization:** Add support for multiple languages for both voice-over and subtitles.

## Generated Videos

This run of the script has generated the following video stories:

- `01_amazon_origin_complete.mp4`
- `02_cozy_bedroom_complete.mp4`
- `03_gentle_touches_complete.mp4`
- `04_bububunny_cables_complete.mp4`
- `05_meeting_sleepy_complete.mp4`
- `fofefa_complete_story.mp4` (a combination of all scenes)


## Enhanced Videos with Cartoon Characters

The project now includes enhanced versions of all videos featuring cartoon-style characters inspired by the original Fofefa plushies. These enhanced videos include:

- **Character Animation:** The original plushie characters have been converted to simple, clean cartoon-style designs with smooth animations
- **Dynamic Movement:** Characters move naturally within their environments, floating, bouncing, and interacting
- **Improved Landscapes:** Enhanced backgrounds with moving elements like swaying vegetation, gentle water movement, and atmospheric effects

### Enhanced Video Files

- `enhanced_01_amazon_origin_complete.mp4` - Magical Amazon River with floating cartoon characters
- `enhanced_02_cozy_bedroom_complete.mp4` - Animated bedroom scene with moving plushie characters
- `enhanced_03_gentle_touches_complete.mp4` - Character interactions showing gentle affection
- `enhanced_04_bububunny_cables_complete.mp4` - Animated Bububunny exploring with bouncy movements
- `enhanced_05_meeting_sleepy_complete.mp4` - Meeting room with invisible sleep spirits moving around
- `fofefa_enhanced_complete_story.mp4` - Complete enhanced story combining all scenes

### Character Designs

The cartoon characters maintain the essence of the original Fofefa plushies:
- **White Bears:** Simple, round cartoon bears with clean lines and friendly expressions
- **Sheep:** Fluffy white bodies with black faces, maintaining the classic sheep design
- **Bububunny:** White cartoon bunny with long ears and pink nose details
- **Sleep Spirits (Dudub@):** Ethereal, gentle characters that bring peaceful sleep

### Running Enhanced Videos

To generate the enhanced videos:

```bash
python3 src/enhanced_video_combiner.py
```

This will create all enhanced videos with cartoon character animations, movement, and dynamic landscapes while preserving the original British female voice-over and subtitles.

