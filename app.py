from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)
DB = "inmar.db"

def normalize(s):
    if not s:
        return s
    s = s.strip()
    if s.lower() == "permiter":
        return "Perimeter"
    return s

def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS location (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT UNIQUE, description TEXT)")
    cur.execute("CREATE TABLE IF NOT EXISTS department (id INTEGER PRIMARY KEY AUTOINCREMENT, location_id INTEGER, name TEXT, description TEXT)")
    cur.execute("CREATE TABLE IF NOT EXISTS category (id INTEGER PRIMARY KEY AUTOINCREMENT, department_id INTEGER, name TEXT, description TEXT)")
    cur.execute("CREATE TABLE IF NOT EXISTS subcategory (id INTEGER PRIMARY KEY AUTOINCREMENT, category_id INTEGER, name TEXT, description TEXT)")
    cur.execute("CREATE TABLE IF NOT EXISTS sku (id INTEGER PRIMARY KEY, name TEXT, location TEXT, department TEXT, category TEXT, subcategory TEXT)")
    metadata = [    
    ("Perimeter","Bakery","Bakery Bread","Bagels"),
    ("Perimeter","Bakery","Bakery Bread","Baking or Breading Products"),
    ("Perimeter","Bakery","Bakery Bread","English Muffins or Biscuits"),
    ("Perimeter","Bakery","Bakery Bread","Flatbreads"),
    ("Perimeter","Bakery","In Store Bakery","Breakfast Cake or Sweet Roll"),
    ("Perimeter","Bakery","In Store Bakery","Cakes"),
    ("Perimeter","Bakery","In Store Bakery","Pies"),
    ("Perimeter","Bakery","In Store Bakery","Seasonal"),
    ("Center","Dairy","Cheese","Cheese Sauce"),
    ("Center","Dairy","Cheese","Specialty Cheese"),
    ("Center","Dairy","Cream or Creamer","Dairy Alternative Creamer"),
    ("Center","Dairy","Cream or Creamer","Whipping Creams"),
    ("Center","Dairy","Cultured","Cottage Cheese"),
    ("Center","Dairy","Refrigerated Baking","Refrigerated Breads"),
    ("Center","Dairy","Refrigerated Baking","Refrigerated English Muffins and Biscuits"),
    ("Center","Dairy","Refrigerated Baking","Refrigerated Hand Held Sweets"),
    ("Center","Dairy","Refrigerated Baking","Refrigerated Pie Crust"),
    ("Center","Dairy","Refrigerated Baking","Refrigerated Sweet Breakfast Baked Goods"),
    ("Perimeter","Deli and Foodservice","Self Service Deli Cold","Beverages"),
    ("Perimeter","Deli and Foodservice","Service Deli","Cheese All Other"),
    ("Perimeter","Deli and Foodservice","Service Deli","Cheese American"),
    ("Perimeter","Floral","Bouquets and Cut Flowers","Bouquets and Cut Flowers"),
    ("Perimeter","Floral","Gifts","Gifts"),
    ("Perimeter","Floral","Plants","Plants"),
    ("Center","Frozen","Frozen Bake","Bread or Dough Products Frozen"),
    ("Center","Frozen","Frozen Bake","Breakfast Cake or Sweet Roll Frozen"),
    ("Center","Frozen","Frozen Breakfast","Frozen Breakfast Entrees"),
    ("Center","Frozen","Frozen Breakfast","Frozen Breakfast Sandwich"),
    ("Center","Frozen","Frozen Breakfast","Frozen Egg Substitutes"),
    ("Center","Frozen","Frozen Breakfast","Frozen Syrup Carriers"),
    ("Center","Frozen","Frozen Desserts or Fruit and Toppings","Pies Frozen"),
    ("Center","Frozen","Frozen Juice","Frozen Apple Juice"),
    ("Center","Frozen","Frozen Juice","Frozen Fruit Drink Mixers"),
    ("Center","Frozen","Frozen Juice","Frozen Fruit Juice All Other"),
    ("Center","GM","Audio Video","Audio"),
    ("Center","GM","Audio Video","Video DVD"),
    ("Center","GM","Audio Video","Video VHS"),
    ("Center","GM","Housewares","Bedding"),
    ("Center","GM","Housewares","Candles"),
    ("Center","GM","Housewares","Collectibles and Gifts"),
    ("Center","GM","Housewares","Flashlights"),
    ("Center","GM","Housewares","Frames"),
    ("Center","GM","Insect and Rodent","Indoor Repellants or Traps"),
    ("Center","GM","Insect and Rodent","Outdoor Repellants or Traps"),
    ("Center","GM","Kitchen Accessories","Kitchen Accessories"),
    ("Center","GM","Laundry","Bleach Liquid"),
    ("Center","GM","Laundry","Bleach Powder"),
    ("Center","GM","Laundry","Fabric Softener Liquid"),
    ("Center","GM","Laundry","Fabric Softener Sheets"),
    ("Center","Grocery","Baking Ingredients","Dry or Canned Milk"),
    ("Center","Grocery","Baking Ingredients","Food Coloring"),
    ("Center","Grocery","Spices","Salt Cooking or Edible or Seasoned"),
    ("Center","Grocery","Spices","Salt Substitute"),
    ("Center","Grocery","Spices","Seasoning Dry"),
    ("Center","Grocery","Stuffing Products","Stuffing Products"),
    ("Perimeter","Seafood","Frozen Shellfish","Frozen Shellfish"),
    ("Perimeter","Seafood","Other Seafood","All Other Seafood"),
    ("Perimeter","Seafood","Other Seafood","Prepared Seafood Entrees"),
    ("Perimeter","Seafood","Other Seafood","Seafood Salads"),
    ("Perimeter","Seafood","Other Seafood","Smoked Fish"),
    ("Perimeter","Seafood","Other Seafood","Seafood Breading Sauces Dips"),
    ]
    loc_map, dept_map, cat_map = {}, {}, {}
    for loc, dept, cat, sub in metadata:
        loc = normalize(loc)
    if loc not in loc_map:
        cur.execute("INSERT OR IGNORE INTO location (name, description) VALUES (?,?)", (loc, f"{loc} location"))
        loc_map[loc] = cur.lastrowid
        dkey = (loc, dept)
    if dkey not in dept_map:
        cur.execute("INSERT OR IGNORE INTO department (location_id, name, description) VALUES (?,?,?)", (loc_map[loc], dept, f"{dept} dept"))
        dept_map[dkey] = cur.lastrowid
        ckey = (loc, dept, cat)
    if ckey not in cat_map:
        cur.execute("INSERT OR IGNORE INTO category (department_id, name, description) VALUES (?,?,?)", (dept_map[dkey], cat, f"{cat} cat"))
        cat_map[ckey] = cur.lastrowid
        cur.execute("INSERT OR IGNORE INTO subcategory (category_id, name, description) VALUES (?,?,?)", (cat_map[ckey], sub, f"{sub} subcat"))
    skus = [
        (1,"SKUDESC1","Perimeter","Bakery","Bakery Bread","Bagels"),
        (2,"SKUDESC2","Perimeter","Deli and Foodservice","Self Service Deli Cold","Beverages"),
        (3,"SKUDESC3","Perimeter","Floral","Bouquets and Cut Flowers","Bouquets and Cut Flowers"),
        (4,"SKUDESC4","Perimeter","Deli and Foodservice","Service Deli","All Other"),
        (5,"SKUDESC5","Center","Frozen","Frozen Bake","Bread or Dough Products Frozen"),
        (6,"SKUDESC6","Center","Grocery","Crackers","Rice Cakes"),
        (7,"SKUDESC7","Center","GM","Audio Video","Audio"),
        (8,"SKUDESC8","Center","GM","Audio Video","Video DVD"),
        (9,"SKUDESC9","Perimeter","GM","Housewares","Beeding"),
        (10,"SKUDESC10","Perimeter","Seafood","Frozen Shellfish","Frozen Shellfish"),
        (11,"SKUDESC11","Perimeter","Seafood","Other Seafood","All Other Seafood"),
        (12,"SKUDESC12","Perimeter","Seafood","Other Seafood","Prepared Seafood Entrees"),
        (13,"SKUDESC13","Perimeter","Seafood","Other Seafood","Salads"),
        (14,"SKUDESC14","Perimeter","Bakery","Bakery Bread","Bagels"),
        (15,"SKUDESC15","Perimeter","Deli and Foodservice","Self Service Deli Cold","Beverages"),
        (16,"SKUDESC16","Perimeter","Floral","Bouquets and Cut Flowers","Bouquets and Cut Flowers"),
        (17,"SKUDESC17","Perimeter","Deli and Foodservice","Service Deli","All Other"),
        (18,"SKUDESC18","Center","Frozen","Frozen Bake","Bread or Dough Products Frozen"),
    ]
    for s in skus:
        cur.execute("INSERT OR REPLACE INTO sku VALUES (?,?,?,?,?,?)", (s[0], s[1], normalize(s[2]), s[3], s[4], s[5]))
    conn.commit()
    conn.close()

init_db()

def rows_to_list(rows):
    return [dict(r) for r in rows]
@app.route("/api/v1/location", methods=["GET"])
def get_locations():
    conn = get_db()
    data = rows_to_list(conn.execute("SELECT * FROM location").fetchall())
    conn.close()
    return jsonify(data)

@app.route("/api/v1/location", methods=["POST"])
def create_location():
    d = request.json
    conn = get_db()
    cur = conn.cursor()
    cur.execute("INSERT OR IGNORE INTO location (name, description) VALUES (?,?)", (normalize(d.get("name")), d.get("description","")))
    conn.commit()
    nid = cur.lastrowid
    conn.close()
    return jsonify({"id": nid, "name": d.get("name")}), 201

@app.route("/api/v1/location/<int:location_id>", methods=["GET","PUT","DELETE"])
def location_by_id(location_id):
    conn = get_db()
    if request.method == "GET":
        row = conn.execute("SELECT * FROM location WHERE id=?", (location_id,)).fetchone()
        conn.close()
        return jsonify(dict(row)) if row else (jsonify({"error":"Not found"}), 404)
    if request.method == "PUT":
        d = request.json
        conn.execute("UPDATE location SET name=?, description=? WHERE id=?", (normalize(d.get("name")), d.get("description",""), location_id))
        conn.commit(); conn.close()
        return jsonify({"message":"Updated"})
    if request.method == "DELETE":
        conn.execute("DELETE FROM location WHERE id=?", (location_id,))
        conn.commit(); conn.close()
        return jsonify({"message":"Deleted"})
@app.route("/api/v1/location/<int:location_id>/department", methods=["GET","POST"])
def departments(location_id):
    conn = get_db()
    if request.method == "GET":
        data = rows_to_list(conn.execute("SELECT * FROM department WHERE location_id=?", (location_id,)).fetchall())
        conn.close()
        return jsonify(data)
    d = request.json
    cur = conn.cursor()
    cur.execute("INSERT OR IGNORE INTO department (location_id, name, description) VALUES (?,?,?)", (location_id, d.get("name"), d.get("description","")))
    conn.commit(); nid = cur.lastrowid; conn.close()
    return jsonify({"id": nid}), 201

@app.route("/api/v1/location/<int:location_id>/department/<int:department_id>", methods=["GET","PUT","DELETE"])
def department_by_id(location_id, department_id):
    conn = get_db()
    if request.method == "GET":
        row = conn.execute("SELECT * FROM department WHERE id=? AND location_id=?", (department_id, location_id)).fetchone()
        conn.close()
        return jsonify(dict(row)) if row else (jsonify({"error":"Not found"}), 404)
    if request.method == "PUT":
        d = request.json
        conn.execute("UPDATE department SET name=?, description=? WHERE id=?", (d.get("name"), d.get("description",""), department_id))
        conn.commit(); conn.close()
        return jsonify({"message":"Updated"})
    if request.method == "DELETE":
        conn.execute("DELETE FROM department WHERE id=?", (department_id,))
        conn.commit(); conn.close()
        return jsonify({"message":"Deleted"})
@app.route("/api/v1/location/<int:location_id>/department/<int:department_id>/category", methods=["GET","POST"])
def categories(location_id, department_id):
    conn = get_db()
    if request.method == "GET":
        data = rows_to_list(conn.execute("SELECT * FROM category WHERE department_id=?", (department_id,)).fetchall())
        conn.close()
        return jsonify(data)
    d = request.json
    cur = conn.cursor()
    cur.execute("INSERT OR IGNORE INTO category (department_id, name, description) VALUES (?,?,?)", (department_id, d.get("name"), d.get("description","")))
    conn.commit(); nid = cur.lastrowid; conn.close()
    return jsonify({"id": nid}), 201

@app.route("/api/v1/location/<int:location_id>/department/<int:department_id>/category/<int:category_id>", methods=["GET","PUT","DELETE"])
def category_by_id(location_id, department_id, category_id):
    conn = get_db()
    if request.method == "GET":
        row = conn.execute("SELECT * FROM category WHERE id=? AND department_id=?", (category_id, department_id)).fetchone()
        conn.close()
        return jsonify(dict(row)) if row else (jsonify({"error":"Not found"}), 404)
    if request.method == "PUT":
        d = request.json
        conn.execute("UPDATE category SET name=?, description=? WHERE id=?", (d.get("name"), d.get("description",""), category_id))
        conn.commit(); conn.close()
        return jsonify({"message":"Updated"})
    if request.method == "DELETE":
        conn.execute("DELETE FROM category WHERE id=?", (category_id,))
        conn.commit(); conn.close()
        return jsonify({"message":"Deleted"})
@app.route("/api/v1/location/<int:location_id>/department/<int:department_id>/category/<int:category_id>/subcategory", methods=["GET","POST"])
def subcategories(location_id, department_id, category_id):
    conn = get_db()
    if request.method == "GET":
        data = rows_to_list(conn.execute("SELECT * FROM subcategory WHERE category_id=?", (category_id,)).fetchall())
        conn.close()
        return jsonify(data)
    d = request.json
    cur = conn.cursor()
    cur.execute("INSERT OR IGNORE INTO subcategory (category_id, name, description) VALUES (?,?,?)", (category_id, d.get("name"), d.get("description","")))
    conn.commit(); nid = cur.lastrowid; conn.close()
    return jsonify({"id": nid}), 201

@app.route("/api/v1/location/<int:location_id>/department/<int:department_id>/category/<int:category_id>/subcategory/<int:subcategory_id>", methods=["GET","PUT","DELETE"])
def subcategory_by_id(location_id, department_id, category_id, subcategory_id):
    conn = get_db()
    if request.method == "GET":
        row = conn.execute("SELECT * FROM subcategory WHERE id=? AND category_id=?", (subcategory_id, category_id)).fetchone()
        conn.close()
        return jsonify(dict(row)) if row else (jsonify({"error":"Not found"}), 404)
    if request.method == "PUT":
        d = request.json
        conn.execute("UPDATE subcategory SET name=?, description=? WHERE id=?", (d.get("name"), d.get("description",""), subcategory_id))
        conn.commit(); conn.close()
        return jsonify({"message":"Updated"})
    if request.method == "DELETE":
        conn.execute("DELETE FROM subcategory WHERE id=?", (subcategory_id,))
        conn.commit(); conn.close()
        return jsonify({"message":"Deleted"})
@app.route("/api/v1/sku/search", methods=["POST"])
def sku_search():
    d = request.json or {}
    if isinstance(d, list):
        keys = ["location","department","category","subcategory"]
        d = dict(zip(keys, d))
    query = "SELECT * FROM sku WHERE 1=1"
    params = []
    for key in ["location","department","category","subcategory"]:
        if d.get(key):
            val = str(d.get(key) or "").strip()
            query += f" AND {key}=?"
            params.append(val)
    conn = get_db()
    data = rows_to_list(conn.execute(query, params).fetchall())
    conn.close()
    return jsonify({"count": len(data), "skus": data})

@app.route("/api/v1/skus", methods=["GET"])
def all_skus():
    conn = get_db()
    data = rows_to_list(conn.execute("SELECT * FROM sku").fetchall())
    conn.close()
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=False, port=5000)