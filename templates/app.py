@app.route("/submittodoitem", methods=["POST"])
def submittodoitem():

    itemName = request.form["itemName"]
    itemDescription = request.form["itemDescription"]

    collection.insert_one({
        "itemName": itemName,
        "itemDescription": itemDescription
    })

    return "Success"
