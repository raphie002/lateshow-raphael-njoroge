# server/seed.py
import csv
from app import app
from models import db, Episode, Guest, Appearance

def seed_database():
    with app.app_context():
        print("Cleaning out existing database records...")
        # Delete appearances first because they depend on guests and episodes
        Appearance.query.delete()
        Episode.query.delete()
        Guest.query.delete()

        print("Reading CSV and seeding data...")
        
        # This assumes seed.csv is in the same folder as seed.py
        try:
            with open('seed.csv', mode='r') as file:
                reader = csv.DictReader(file)
                
                # Sets to track unique names/dates to avoid duplicate database entries
                seen_episodes = {} # dict of date: episode_object
                seen_guests = {}   # dict of name: guest_object

                for row in reader:
                    # 1. Handle Guest
                    # Common headers: 'Raw_Guest_List' or 'Guest'
                    guest_name = row.get('Raw_Guest_List') or row.get('Guest')
                    
                    if guest_name and guest_name not in seen_guests:
                        # Common headers for occupation: 'GoogleKnow_ID', 'Group', or 'Occupation'
                        occupation = row.get('GoogleKnow_ID') or row.get('Group') or "Unknown"
                        
                        guest = Guest(name=guest_name, occupation=occupation)
                        db.session.add(guest)
                        seen_guests[guest_name] = guest
                    
                    # 2. Handle Episode
                    # Common headers: 'Show' or 'Date'
                    episode_date = row.get('Show') or row.get('Date')
                    
                    if episode_date and episode_date not in seen_episodes:
                        episode_num = len(seen_episodes) + 1
                        episode = Episode(date=episode_date, number=episode_num)
                        db.session.add(episode)
                        seen_episodes[episode_date] = episode

                # Save the guests and episodes so we can link them in Appearances if needed
                db.session.commit()
                print(f"Successfully seeded {len(seen_guests)} guests and {len(seen_episodes)} episodes!")

        except FileNotFoundError:
            print("Error: 'seed.csv' not found. Ensure the file is in the 'server' directory.")
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == '__main__':
    seed_database()