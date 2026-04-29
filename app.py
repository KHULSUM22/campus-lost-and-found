from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# This is your storage list
items = []

@app.route('/')
def home():
    # Pass the 'items' list to index.html
    return render_template('index.html', items=items)

@app.route('/add', methods=['POST'])
def report_item():
    # Get the data from your HTML form fields
    # Make sure 'item_name' and 'category' match the 'name' attribute in your HTML
    name = request.form.get('item_name')
    category = request.form.get('category')
    contact = request.form.get('contact')
    
    if name:
        new_item = {"name": name, "category": category ,"contact":contact}
        items.append(new_item)
    
    # Send the user back to the home page to see the update
    return redirect('/')
@app.route('/search')
def search():
    query = request.args.get('query', '').lower()
    # This 'list comprehension' filters our items based on the name
    filtered_items = [i for i in items if query in i['name'].lower()]
    return render_template('index.html', items=filtered_items)

if __name__ == '__main__':
    app.run(debug=True, port =8080)

