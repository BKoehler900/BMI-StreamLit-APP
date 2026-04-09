import streamlit as st

st.set_page_config(page_title='BMI Calculator', page_icon='⚖️', layout='centered')

st.title('BMI Calculator')
st.write('Enter your weight in kilograms and height in meters to calculate your BMI.')

weight = st.number_input('Weight (kg)', min_value=0.0, format='%.2f')
height = st.number_input('Height (m)', min_value=0.0, format='%.2f')

if st.button('Calculate BMI'):
    if height <= 0:
        st.error('Height must be greater than 0 meters.')
    elif weight <= 0:
        st.error('Weight must be greater than 0 kilograms.')
    else:
        bmi = weight / (height * height)
        st.success(f'Your BMI is: {bmi:.2f}')

        if bmi < 18.5:
            category = 'Underweight'
        elif bmi < 25:
            category = 'Normal weight'
        elif bmi < 30:
            category = 'Overweight'
        else:
            category = 'Obesity'

        st.info(f'Category: {category}')

st.caption('Formula used: BMI = Weight / (Height × Height)')
# BMI Calculator (Streamlit)

A simple BMI Calculator built with Streamlit.

## Inputs
- Weight in kilograms (kg)
- Height in meters (m)

## Formula
BMI = Weight / (Height × Height)

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Upload these files to a GitHub repository.
2. Go to Streamlit Community Cloud.
3. Create a new app and connect your GitHub repository.
4. Select `app.py` as the main file.
5. Deploy.
streamlit>=1.36
