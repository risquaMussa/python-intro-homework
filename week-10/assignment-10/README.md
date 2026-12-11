County Information Search Tool

Project Description

This project is a Python command-line application that retrieves country information from the REST Countries API. Users can search for a country and view its capital, region, population, and area.

API Used 
REST Countries API v5

Installation 
1. clone the repository 
2. Navigate to the project folder 
3. create and active a virtual enviroment 
4. install the required package 

pip install -r requirements.txt

How to Run

Run the following command:

python main.py

CLI Interaction

The program asks the user to enter a country name. It searches the available country records and displays the matching country's:

Name

Capital

Region

Population

Area (km²)

The search is case-insensitive. If the country is not found, the program displays a message saying "Country not found. Please try again."