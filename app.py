from flask import Flask, render_template, request
import pickle
import numpy as np

# ===================== Flask Setup =====================
fireApp = Flask(__name__)   


# ===================== Load Model + Scaler =====================

model_file   = "models/ridge.pkl"
scaler_file  = "models/scaler.pkl"

fire_model   = pickle.load(open(model_file, "rb"))
scale_model  = pickle.load(open(scaler_file, "rb"))


# ===================== Main Page ======================
@fireApp.route("/")
def main_window():
    return render_template("home.html") 


# ===================== Prediction Route ======================
@fireApp.route("/fire-analyzer", methods=["POST","GET"])  
def analyze_fwi():

    output_value = None

    if request.method == "POST":

        data = [
            float(request.form["Temperature"]),
            float(request.form["RH"]),
            float(request.form["Ws"]),
            float(request.form["Rain"]),
            float(request.form["FFMC"]),
            float(request.form["DMC"]),
            float(request.form["ISI"]),
            float(request.form["Classes"]),
            float(request.form["Region"])
        ]

        # scaling input
        scaled_input = scale_model.transform([data])

        # predicting FWI
        output_value = round(fire_model.predict(scaled_input)[0],3)


    return render_template("home.html", prediction=output_value)



# ===================== Run App =====================
if __name__ == "__main__":
    fireApp.run(debug=True)
