from flask import Flask, request, jsonify
import boto3

app = Flask(__name__)
dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
table = dynamodb.Table('StudentTasks')

@app.route('/')
def index():
    return "Assignment 2: DynamoDB CRUD Active"

# 1. CREATE (Satisfies 5 Datatypes)
@app.route('/create')
def create():
    table.put_item(Item={
        'TaskID': 'Lab5',            # String (S)
        'Priority': 1,               # Number (N)
        'IsUrgent': True,            # Boolean (BOOL)
        'SubTasks': ['Draft', 'PDF'],# List (L)
        'Metadata': {'Year': 2026}   # Map (M)
    })
    return "Create Success"

# 2. READ
@app.route('/read/<id>')
def read(id):
    item = table.get_item(Key={'TaskID': id})
    return jsonify(item.get('Item', 'Not Found'))

# 3. UPDATE
@app.route('/update/<id>')
def update(id):
    table.update_item(
        Key={'TaskID': id},
        UpdateExpression="set IsUrgent = :val",
        ExpressionAttributeValues={':val': False}
    )
    return "Update Success"

# 4. DELETE
@app.route('/delete/<id>')
def delete(id):
    table.delete_item(Key={'TaskID': id})
    return "Delete Success"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001) # Run on 5001 to avoid Nginx conflicts
