from flask import *
import pickle as pk
file = open('model.pkl','rb')
model = pk.load(file)
app = Flask(__name__)
food_mapper = {
    1: "Pizza",
    2: "Burger",
    3: "Pasta",
    4: "Lasagna",
    5: "Spaghetti",
    6: "Risotto",
    7: "Ravioli",
    8: "Gnocchi",
    9: "Croissant",
    10: "Baguette",
    11: "Crepe",
    12: "Quiche",
    13: "Macaron",
    14: "Bruschetta",
    15: "Tiramisu",
    16: "Paella",
    17: "Churros",
    18: "Gazpacho",
    19: "Tapas",
    20: "Tortilla Española",
    21: "Fish and Chips",
    22: "Shepherd's Pie",
    23: "Roast Beef",
    24: "Yorkshire Pudding",
    25: "Apple Pie",
    26: "Pretzel",
    27: "Bratwurst",
    28: "Schnitzel",
    29: "Sauerkraut",
    30: "Black Forest Cake",
    31: "Waffles",
    32: "Mussels",
    33: "Belgian Fries",
    34: "Cheese Fondue",
    35: "Raclette",
    36: "Swedish Meatballs",
    37: "Smoked Salmon",
    38: "Danish Pastry",
    39: "Herring",
    40: "Meat Pie",
    41: "Greek Salad",
    42: "Moussaka",
    43: "Feta Pie",
    44: "Pierogi",
    45: "Goulash",
    46: "Cottage Pie",
    47: "Carbonara",
    48: "Cannoli",
    49: "Cheesecake",
    50: "Gelato"
}
@app.route('/')
def index():
    return render_template('index.html')
@app.route('/predict' , methods = ['POST','GET'])
def predict():
    try:
        values = request.get_json()
        modified_list = list()
        for i in range(int(len(values)/2)):
            modified_list.append(values[i])
        for value in modified_list :
            if '-' in value:
                new_value = value.replace('-','')
                modified_list[0] = int(new_value)
        for i in range(len(modified_list)):
            modified_list[i] = int(modified_list[i])

        prediction = model.predict([modified_list])
        return f'Sales: {str(round(prediction[0]))} , Item Name: {food_mapper[modified_list[2]]}'
    except Exception as e:
        return 'No values Entered!!'
if __name__ == '__main__':
    app.run(debug=True)

