# Currency Converter

A simple web application built with Python and Flask to convert currency from USD to other currencies using the Open Exchange Rates API. The application allows users to input an amount in USD, select a target currency, and see the conversion result. It also stores and displays the conversion history.

## Features

- Converts currency from USD to other currencies using real-time rates.
- Displays conversion history with details like amount in USD, target currency, and converted amount.
- Simple and user-friendly interface with a form for input and a table for history.
- Fetches live data from [Open Exchange Rates API](https://open.er-api.com/v6/latest/USD).

## Tech Stack

- **Backend**: Flask (Python)
- **API**: Open Exchange Rates API for live currency data
- **Frontend**: HTML (with Jinja templating)
- **Database**: In-memory history (no persistent storage; can be replaced with a database)
- **Libraries**:
  - Flask
  - Requests

## Setup and Installation

### Prerequisites

- Python 3.7+
- `pip` (Python package installer)

### 1. Clone the repository

```bash
git clone https://github.com/allan-tang-engineering/Jump_Assessment.git
```

### 2. Create a virtual environment (optional but recommended)
```bash
python -m venv venv
```

### 3. Activate the virtual environment
- On Windows:
    - ```bash
        venv\Scripts\activate
- On macOS/Linux:
    - ```bash
        source venv/bin/activate
### 4. Install dependencies
```bash
pip install -r requirements.txt
```

### 5. Run the application
```bash
python app.py
```
The app will run on http://127.0.0.1:5001. Open this URL in your browser to use the currency converter.


## Usage
- Enter the amount in USD.

- Select the target currency from the dropdown.

- Click the "Convert" button to see the converted amount.

- View the conversion history below the form, which lists all conversions made during the session.


## Conversion History

The app keeps track of all conversions made in the session. Each entry includes:

- The amount in USD

- The target currency

- The converted amount

This history is displayed in a table format.



## Future Improvements

If I had more time, I would improve and add the following features to enhance the functionality and user experience of the currency converter:

1. **Persistent Storage for Conversion History**:
   - Currently, the conversion history is stored in-memory, which means it is lost when the server is restarted. To improve this, I would integrate a database (such as SQLite or PostgreSQL) to persist the conversion history across sessions.

2. **User Authentication**:
   - I would add a user authentication system (using tools like Flask-Login or OAuth) to allow users to save and access their own conversion history, preferences, and other data securely.

3. **Enhanced Error Handling**:
   - Improve the error handling by providing more detailed feedback to the user when the API is unavailable or when an invalid currency is selected. This could include fallback data sources or custom error pages.

4. **Currency Rate Caching**:
   - To improve performance and reduce API calls, I would implement a caching mechanism (using Redis or a similar caching system) to store the conversion rates for a certain period of time. This would decrease the load on the external API and speed up the app.

5. **Improved Frontend (UI/UX)**:
   - I would use front-end frameworks like **Bootstrap** or **Tailwind CSS** to enhance the user interface, making it more responsive and visually appealing.
   - Add real-time updates with **AJAX** or **WebSockets** so users can see conversion results without refreshing the page.

6. **Support for More Currencies**:
   - Extend the currency options by adding more target currencies to the form. This could be done dynamically based on the available currencies from the API.

7. **Unit Tests and Continuous Integration**:
   - I would write unit tests using **pytest** or **unittest** to test the conversion logic, API integration, and other core parts of the app.
   - Implement **Continuous Integration (CI)** pipelines using GitHub Actions or Travis CI to ensure that tests run automatically on every push.

8. **API Rate Limiting**:
   - Implement API rate limiting to handle scenarios where the external currency API might limit the number of requests. This would prevent the app from hitting API limits, especially during heavy use.

9. **Currency Graphs/Charts**:
   - Add a feature to visualize historical conversion data with interactive graphs or charts (using libraries like **Chart.js** or **Plotly**) to show trends in currency conversion over time.

10. **Mobile-Friendly Design**:
    - Further optimize the app for mobile users by ensuring a smooth and responsive design on all devices.

By implementing these enhancements, the currency converter would become more robust, user-friendly, and scalable for real-world use cases.


