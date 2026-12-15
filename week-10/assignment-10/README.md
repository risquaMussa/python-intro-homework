# Country Information Search Tool

**Created by:** Risqua Mussa  
**Course:** Code the Dream – Python Introduction     
**Final Project:** Weeks 10 and 11

## Project Description

This project is a Python command-line application that retrieves country information from the REST Countries API. Users can search for a country and view its capital, region, population, and area.

The project also includes a population visualization feature that allows users to select a region and compare the populations of countries in that region.

## API Used

- REST Countries API v5

## Installation

1. Clone the repository.
2. Navigate to the project folder.
3. Create and activate a virtual environment.
4. Install the required dependencies:

```bash
pip install -r requirements.txt
```

5. Create a `.env` file in the project folder and add your API key:

```text
RESTCOUNTRIES_API_KEY=your_api_key_here
```

**Important:** Keep your `.env` file private. Do not upload it to GitHub.

## How to Run

Run the application from your terminal:

```bash
python main.py
```

## CLI Interaction

The application allows users to:

- Enter a country name to search for information.
- View the country's capital, region, population, and area.
- Search using different country names.
- Enter a region, such as Asia, Europe, or Africa, to generate a population chart.

If a country is not found, the application displays a message.

## Visualization

For Week 11, I chose **Option A – Data Visualization with Matplotlib**.

I extended my project by adding a population visualization feature. Users can enter a region, and the application generates a bar chart comparing the populations of countries in that region.

The chart:
- Displays countries from highest to lowest population.
- Shows population in millions.
- Includes a descriptive title and labeled axes.
- Uses rotated country labels for readability.
- Saves the chart as `country_population.png`.

I chose a bar chart because it makes it easier to compare population sizes between countries and identify which countries have the largest populations.

## Video Demonstration

In this video, I demonstrate how the country search tool works and show the population visualization feature. I also explain one technical decision I made while developing the project.

**Watch my project demonstration:** [Click here to watch](https://www.loom.com/share/26166641b5df4b948d24a24c56ce0462)

## Technologies Used

- Python
- REST Countries API v5
- Requests
- Matplotlib
- python-dotenv

## Future Improvements

In the future, I would like to add:
- CSV export functionality.
- More chart customization options.
- Additional ways to filter and explore country information.
