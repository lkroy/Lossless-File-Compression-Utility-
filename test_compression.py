import os

def calculate_compression_ratio(original_file, compressed_file):
    try:
        # Get file sizes in bytes
        original_size = os.path.getsize(original_file)
        compressed_size = os.path.getsize(compressed_file)

        if original_size == 0:
            print("The original file is empty!")
            return

        # Calculate space saved
        saved_space = original_size - compressed_size
        percentage_saved = (saved_space / original_size) * 100

        print("--- Compression Results ---")
        print(f"Original Size ('{original_file}'):   {original_size} bytes")
        print(f"Compressed Size ('{compressed_file}'): {compressed_size} bytes")
        print(f"Space Saved:                     {saved_space} bytes")
        print("-" * 35)
        print(f"Compression Ratio:               {percentage_saved:.2f}% reduction in file size")
        print("-" * 35)

        if percentage_saved > 0:
            print("✅ Great! The compression works perfectly. ")
        else:
            print("⚠️ Note: The file is too small. Try putting a larger block of text in sample.txt to see real results.")
            
    except FileNotFoundError as e:
        print(f"Error: Could not find the file. Please make sure you ran the Huffman compressor first. ({e})")

if __name__ == "__main__":
    # Make sure the file names match your actual files
    calculate_compression_ratio("sample.txt", "sample.bin")