import subprocess
import os
import glob

def process_audio(input_file, output_file):
    # EBU R128 loudness standard (Spotify/Apple Music spec)
    command = [
        "ffmpeg", "-y", "-i", input_file,
        "-filter:a", "loudnorm=I=-14:LRA=11:TP=-1.5",
        "-b:a", "320k", output_file
    ]
    result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.returncode == 0

def batch_process(directory="."):
    print("Scanning directory for .wav files...")
    
    # Find all .wav files in the current folder
    wav_files = glob.glob(os.path.join(directory, "*.wav"))
    
    if not wav_files:
        print("No .wav files found. Drop some into the folder and try again.")
        return

    print(f"Found {len(wav_files)} files. Starting batch normalization...\n")
    
    success_count = 0
    for wav_path in wav_files:
        # Extract the filename without the extension
        base_name = os.path.splitext(os.path.basename(wav_path))[0]
        mp3_path = os.path.join(directory, f"{base_name}_normalized.mp3")
        
        print(f"Normalizing: {base_name}.wav -> {base_name}_normalized.mp3")
        
        if process_audio(wav_path, mp3_path):
            success_count += 1
        else:
            print(f"❌ Failed to process {base_name}.wav")
            
    print(f"\nBatch complete! Successfully processed {success_count}/{len(wav_files)} files.")

# --- EXECUTION ---
if __name__ == "__main__":
    # Runs the batch processor in the folder where the script is located
    batch_process()