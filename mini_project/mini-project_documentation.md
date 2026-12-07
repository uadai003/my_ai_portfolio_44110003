# REAL-ESTATE LISTING ASSISTANT

## **PROBLEM STATEMENT:**

The real estate industry involves a large number of property listings, making it difficult for buyers to identify suitable properties based on their budget, preferred location, number of bedrooms, furnishing, and required amenities.

Real estate agents also face challenges in presenting property information attractively and comparing prices across different localities.

The objective of this mini-project is to develop an AI-powered **Real Estate Listing Assistant** that simplifies property discovery, helps buyers filter listings according to their preferences, generates attractive property descriptions, and provides locality-based price comparisons.

The system uses Streamlit for the user interface, Pandas for data processing, and the Groq API for AI-powered features.

## **THE SOLUTION:**

EstateWise is an interactive web application designed to make property searching and listing management easier and more efficient.

The application allows users to upload property listing data in CSV format or use the provided sample dataset. It validates the uploaded data, displays property information, and calculates price per square foot using Pandas.

The application provides the following solutions:

- **Smart Property Search:** Extracts buyer preferences from natural-language requests and converts them into editable filters.
- **Property Filtering:** Filters properties based on budget, BHK, locality, furnishing, and amenities.
- **Property Listing Display:** Presents property details through a clean and user-friendly interface.
- **AI Description Generation:** Generates attractive 70-word property descriptions using only the facts and amenities available in the selected listing.
- **Locality Price Analysis:** Calculates average price per square foot and compares individual properties with their locality average.

The application combines AI capabilities with data-driven calculations to provide accurate and useful property information.

![image.png](image.png)

## **PROMPTS AND WORKFLOW:**

### **AI Prompts Used**

**1. Buyer Preference Extraction Prompt**

"Convert the buyer's natural-language request into structured JSON containing budget, minimum BHK, maximum BHK, locality, furnishing preference, must-have amenities, and excluded amenities. Do not invent preferences that are not mentioned by the buyer."

![image.png](image%201.png)

**2. Property Description Generation Prompt**

"Write an attractive and natural property listing description of exactly 70 words. Use only the facts and amenities present in the selected property record. Do not invent nearby places, facilities, connectivity, investment returns, or future price appreciation."

![image.png](image%202.png)

### **Project Workflow**

1. The user opens the EstateWise application.
2. The user uploads a property CSV file or loads the sample dataset.
3. The application validates the dataset and displays the property records.
4. The buyer enters their requirements in natural language.
5. The Groq API extracts the requirements into structured JSON.
6. The user reviews and edits the extracted preferences.
7. Pandas filters the property dataset according to the selected preferences.
8. The matching properties are displayed with their price per square foot.
9. The user selects a property to generate an AI-powered description.
10. The application calculates locality averages and compares property prices.

## **SAMPLE INPUTS OR OUTPUTS:**

### **Sample Input 1 – Property Search**

Buyer request

"I am looking for a 2 BHK property in Sholinganallur with a budget below 85 lakhs, semi-furnished, and with a lift."

Expected extracted preferences

```
{
  "budget_lakhs": 85,
  "min_bhk": 2,
  "max_bhk": 2,
  "locality": "Sholinganallur",
  "furnishing": "Semi",
  "must_have_amenities": ["Lift"],
  "exclude_amenities": []
}
```

The application applies these filters using Pandas and displays matching properties from the dataset.

![image.png](image%203.png)

### **Sample Input 2 – Property Description**

Selected property

- Listing ID: CHINOO03
- BHK: 2
- Locality: Sholinganallur
- Area: 1,000 sq. ft.
- Price: ₹61.1 lakhs
- Amenities: Children's Play Area, Balcony, Swimming Pool, Lift

Sample generated output

A comfortable 2 BHK property located in Sholinganallur, offering 1,000 square feet of built-up area at a price of ₹61.1 lakhs. The listing includes a children's play area, balcony, swimming pool, and lift. These amenities provide useful features for buyers exploring residential options. This property presents a practical choice for individuals seeking a home with the specified configuration, area, price, and listed facilities in Sholinganallur.

Note: This is an illustrative description, not a verified output from your running Groq API. The actual generated description should be checked against the listing row.

![image.png](image%204.png)

### **Sample Input 3 – Locality Price Comparison**

The user selects a property and requests a comparison with the average price per square foot in its locality.

**Expected output:** The application calculates the locality average using Pandas and identifies whether the selected property is above, below, or at the average price.

![image.png](image%205.png)

## **TEST RESULTS:**

The application is designed to handle normal inputs, invalid files, empty results, and AI API errors.

| Test Case | Expected Result | Status |
| --- | --- | --- |
| Upload a valid property CSV | Dataset loads and displays correctly | To be tested |
| Upload an empty CSV | Clear error message is displayed | To be tested |
| Upload a CSV with missing columns | Missing columns are identified | To be tested |
| Search using a valid buyer request | Matching properties are displayed | To be tested |
| Search with a budget below all listings | Empty-result message is displayed | To be tested |
| Filter by locality and BHK | Correct properties are filtered | To be tested |
| Generate a property description | Description uses listing facts only | To be tested |
| Select a property with no amenities | No unsupported amenities are added | To be tested |
| Compare property with locality average | Correct comparison is calculated | To be tested |
| Use an invalid Groq API key | Clear API authentication error is displayed | To be tested |

The test cases are prepared for the project. Mark them Pass or Fail only after running the application and verifying the actual results.

![image.png](image%206.png)

## **IMPROVEMENTS OR FUTURE ENHANCEMENTS:**

The current application can be enhanced with additional features to make it more useful for real estate buyers and agents.

- **Interactive Property Map:** Display property locations on an interactive map.
- **Advanced Search Filters:** Add filters for property age, floor number, facing direction, and parking availability when those fields exist in the dataset.
- **Property Image Gallery:** Allow agents to upload property photographs and display them in listing cards.
- **User Authentication:** Provide secure login for agents and buyers.
- **Saved Properties:** Allow users to bookmark and compare their favourite listings.
- **PDF Report Generation:** Generate downloadable property comparison reports.
- **Database Integration:** Replace the CSV dataset with a database for managing larger property collections.
- **Improved AI Validation:** Strengthen automated checks to ensure generated descriptions contain only verified listing information.
- **Deployment:** Host the application on Streamlit Community Cloud for public access.

## **FINAL CONCLUSION:**

The EstateWise Real Estate Listing Assistant successfully demonstrates how Generative AI and data-processing techniques can be combined to simplify property discovery and listing management.

The project uses Streamlit to create an interactive interface, Pandas to perform accurate filtering and price calculations, and the Groq API to extract buyer preferences and generate property descriptions.

By combining AI-generated content with structured property data, the application aims to provide relevant property recommendations, clear price comparisons, and attractive listing descriptions while reducing unsupported claims.

This mini-project provides practical experience in building an AI-powered full-stack application, handling datasets, integrating APIs, designing user interfaces, and preparing a project for deployment.