import sys

def repeat_text_to_file(filename="output.txt", total_reps=999999999):
    text = input("Enter Text: ") + "\n"
    chunk_size = 1000000  # Number of repetitions per write cycle
    chunk = text * chunk_size
    
    iters = total_reps // chunk_size
    
    with open(filename, "w") as f:
        for _ in range(iters):
            f.write(chunk)
            
    print(f"Done! Saved to {filename}")


repeat_text_to_file()
