# Textile Color Matcher & RGB/HEX Viewer

**AI234 Capstone Project — Roll No. 25TE043**  
Department of Textile Engineering, Mehran University of Engineering and Technology (MUET), Jamshoro.

## Project overview

A Streamlit application that lets users select two fabric colours using colour pickers, displays them side by side, shows their RGB and HEX values, and calculates a basic colour difference score.

## Required assignment features

- Select two fabric colours using Streamlit colour pickers
- Display both colours side by side
- Calculate a basic colour difference score

## Additional features

- Display RGB and HEX values in a comparison table
- Show a normalized 0–100 difference indicator
- Explain the calculation
- Download the selected colour values as CSV
- Include a limitations and responsible-use note

## Files

```text
25TE043_Textile_Color_Matcher_RGB_HEX_Viewer/
├── app.py
├── requirements.txt
└── README.md
```

## Run locally

1. Install Python 3.9 or later.
2. Open a terminal in this folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the app:

   ```bash
   streamlit run app.py
   ```

5. Open the local URL displayed in the terminal (usually `http://localhost:8501`).

## Deploy on Streamlit Community Cloud

1. Create a public GitHub repository.
2. Upload `app.py`, `requirements.txt` and `README.md`.
3. Sign in to Streamlit Community Cloud with GitHub.
4. Create a new app, select the repository and branch, and set the main file path to `app.py`.
5. Deploy and test the public app URL.

## Calculation note

The application uses Euclidean distance in 8-bit RGB space:

`distance = sqrt((R1-R2)^2 + (G1-G2)^2 + (B1-B2)^2)`

The distance is normalized to a 0–100 scale. This is a basic numerical comparison, not a perceptually uniform colour-difference formula such as CIEDE2000.

## Responsible use and limitations

Digital screen colours may differ from actual fabric appearance due to monitor calibration, lighting, surface texture, dyeing and finishing. The score is an educational indicator only; it is not an official textile colour-matching or quality-control result. Industrial decisions should use calibrated instruments and an appropriate standardized method.

## Assignment details

- Course: Artificial Intelligence (AI234)
- Assigned topic: Textile Color Matcher & RGB/HEX Viewer
- Roll number: 25TE043
- Department: Textile Engineering
- University: MUET, Jamshoro
- Instructor: Dr. Pardeep Kumar Gianchandani
