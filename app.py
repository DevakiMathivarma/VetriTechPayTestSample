import os
from flask import Flask, render_template, redirect, url_for, jsonify, request, flash
from models import db, Product, Order
import stripe

from dotenv import load_dotenv
load_dotenv()

stripe.api_key = os.getenv('STRIPE_SECRET_KEY')

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'dev')
app.config.update(SQLALCHEMY_DATABASE_URI="sqlite:///pay.db", SQLALCHEMY_TRACK_MODIFICATIONS=False)
db.init_app(app)

@app.route('/')
def shop():
    prods = Product.query.all()
    return render_template('shop.html', products=prods, publishable_key=os.getenv('STRIPE_PUBLISHABLE_KEY'))

@app.route('/create-checkout-session', methods=['POST'])
def create_session():
    domain = request.url_root
    data = request.form
    prod = Product.query.get(int(data['product_id']))
    checkout_session = stripe.checkout.Session.create(
        payment_method_types=["card"],
        line_items=[{
            "price_data": {"currency":"usd","product_data":{"name":prod.name},"unit_amount":prod.price},
            "quantity": int(data['quantity'])
        }],
        mode="payment",
        success_url= domain + "success?session_id={CHECKOUT_SESSION_ID}",
        cancel_url= domain + "cancel"
    )
    order = Order(stripe_id=checkout_session.id, amount=prod.price*int(data['quantity']), status='pending')
    db.session.add(order); db.session.commit()
    return redirect(checkout_session.url, code=303)

@app.route('/success')
def success():
    session_id = request.args.get('session_id')
    session = stripe.checkout.Session.retrieve(session_id)
    order = Order.query.filter_by(stripe_id=session_id).first()
    order.status = session.payment_status
    db.session.commit()
    return render_template('success.html', amount=session.amount_total/100)

@app.route('/cancel')
def cancel():
    return render_template('cancel.html')

@app.route('/admin')
def admin():
    orders = Order.query.order_by(Order.created_at.desc()).all()
    return render_template('admin.html', orders=orders)
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)