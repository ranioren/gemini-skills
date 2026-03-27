import gkeepapi
import sys
import os

def summarize_notes(email, password_or_token, output_file):
    keep = gkeepapi.Keep()
    
    # Login logic
    try:
        # Check if the "password" is actually a long token (Master Token/OSID)
        if len(password_or_token) > 100: 
            print("Authenticating with token...")
            keep.resume(email, password_or_token)
        else:
            print(f"Attempting password login for: {email}")
            keep.login(email, password_or_token)
    except Exception as e:
        print(f"Error: Authentication failed. {e}")
        return

    # Fetch notes
    notes = keep.all()
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("# My Tasks from Google Keep\n\n")
        count = 0
        for note in notes:
            # We treat all notes as potential tasks
            title = note.title if note.title else "Untitled Note"
            text = note.text.replace('\n', ' ')
            # Truncate to one sentence (rough approximation)
            summary = text.split('.')[0] + '.' if '.' in text else text
            
            f.write(f"- **{title}**: {summary}\n")
            count += 1
        
        if count == 0:
            f.write("No tasks found.")
            
    print(f"Success: Summarized {count} notes into {output_file}")

if __name__ == "__main__":
    email = sys.argv[1] if len(sys.argv) > 1 else "ontheran@gmail.com"
    password_or_token = sys.argv[2] if len(sys.argv) > 2 else None
    output_file = sys.argv[3] if len(sys.argv) > 3 else "whats-my-tasks.md"
    
    # Try loading from keep_token.txt if no password provided
    if not password_or_token and os.path.exists("keep_token.txt"):
        with open("keep_token.txt", "r") as f:
            password_or_token = f.read().strip()
            
    if not password_or_token:
        print("Error: No password or token provided.")
        sys.exit(1)
        
    summarize_notes(email, password_or_token, output_file)
