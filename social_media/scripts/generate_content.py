import datetime
import sys

def generate_post(topic):
    # Einfache KI-gestützte Content-Generierung (Template-basiert für MVP)
    timestamp = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f"social_media/drafts/post_{timestamp}.txt"
    content = f"--- THEMA: {topic} ---\n\n"
    content += f"Hier ist ein Entwurf für dich zum Thema '{topic}'.\n\n"
    content += "Schau mal, ob das passt! #Automation #AI #SocialMedia\n"
    
    with open(filename, 'w') as f:
        f.write(content)
    return filename

if __name__ == "__main__":
    topic = sys.argv[1] if len(sys.argv) > 1 else "Allgemein"
    path = generate_post(topic)
    print(f"Post erstellt: {path}")
