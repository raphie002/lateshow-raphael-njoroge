# Late Show API
This is a Flask-based RESTful API designed to manage and track guest appearances on "The Late Show." It features a many-to-many relationship between Episodes and Guests through an Appearances table, complete with data validation and cascade deletion logic.

## Project Setup
1. Repository Configuration:
     
     Ensure your repository is private and named lateshow-raphael-njoroge.

2. Environment Installation:
     
     Install the necessary dependencies using pipenv:

     ```
      pipenv install
      pipenv shell
     ```

3. Database Migration:
     
     Initialize and upgrade your database schema:

     ```
      export FLASK_APP=server/app.py
      flask db init
      flask db migrate -m "Initial migration"
      flask db upgrade
     ```

4. Seeding Data:

    Ensure your seed.csv file is located in the server/ directory, then run the seed script to populate the database:

     ```
      python server/seed.py
     ```

5. Running the API:

     Start the Flask server on the default port:

     ```
      python server/app.py
    ```
   The server will be available at http://127.0.0.1:5555.

## API Endpoints
### Episodes
  - GET /episodes: Returns a list of all episodes containing id, date, and number.

  - GET /episodes/:id: Returns details for a specific episode, including its associated appearances and the guests appearing in them.

    - Returns 404 with an error message if the episode is not found.

### Guests
  - GET /guests: Returns a list of all guests with their id, name, and occupation.

### Appearances
  - POST /appearances: Creates a new appearance associated with an existing episode and guest.

    - Required Body: { "rating": 5, "episode_id": 1, "guest_id": 1 }.

    - Validation: Ratings must be between 1 and 5 inclusive.

    - Returns 400 with an error message if validation fails.

## Models & Relationships
   - Episode: Has many Appearances. Deleting an episode will cascade and delete its associated appearances.

   - Guest: Has many Appearances.

   - Appearance: Acts as the join table, belonging to one Episode and one Guest.

## Testing
A Postman collection is provided in the repository to test all endpoints. Import challenge-4-lateshow.postman_collection.json into Postman to verify functionality.

### Final Submission Checklist
  - [ ] Repository is PRIVATE.

  - [ ] Repository name follows lateshow-firstname-lastname.

  - [ ] POST /appearances returns 400 for invalid ratings.

  - [ ] Cascade deletes are functional.

  - [ ] Recursion depth is limited using serialization rules.