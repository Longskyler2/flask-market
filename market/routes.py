from market import app, db
from flask import render_template, redirect, url_for, flash, request
from market.models import Item, User
from market.forms import RegisterForm, LoginForm, PurchaseItemForm, SellItemForm
from flask_login import login_user, logout_user, login_required, current_user


@app.route('/')
@app.route('/home')
def home_page():
    return render_template('home.html')


@app.route('/market', methods=['GET', 'POST'])
@login_required
def market_page():
    purchase_form = PurchaseItemForm()
    selling_form = SellItemForm()
    if request.method == 'POST':
        # Handle purchase
        purchased_item_name = request.form.get('purchased_item')
        if purchased_item_name:
            item = Item.query.filter_by(name=purchased_item_name).first()
            if item:
                if current_user.can_purchase(item):
                    item.buy(current_user)
                    flash(f'You purchased {item.name} for ${item.price:,}!', category='success')
                else:
                    flash(f'Insufficient funds to purchase {item.name} (${item.price:,}).', category='danger')

        # Handle sell
        sold_item_name = request.form.get('sold_item')
        if sold_item_name:
            item = Item.query.filter_by(name=sold_item_name).first()
            if item:
                if current_user.can_sell(item):
                    item.sell(current_user)
                    flash(f'You sold {item.name} back to the market for ${item.price:,}!', category='success')
                else:
                    flash(f'Something went wrong selling {item.name}.', category='danger')

        return redirect(url_for('market_page'))

    # GET
    items = Item.query.filter_by(owner=None).all()
    owned_items = Item.query.filter_by(owner=current_user).all()
    return render_template(
        'market.html',
        items=items,
        owned_items=owned_items,
        purchase_form=purchase_form,
        selling_form=selling_form,
    )


@app.route('/register', methods=['GET', 'POST'])
def register_page():
    form = RegisterForm()
    if form.validate_on_submit():
        new_user = User(
            username=form.username.data,
            email_address=form.email_address.data,
            password=form.password1.data,
        )
        db.session.add(new_user)
        db.session.commit()
        login_user(new_user)
        flash(f'Account created! Welcome, {new_user.username}.', category='success')
        return redirect(url_for('market_page'))
    if form.errors:
        for err_msgs in form.errors.values():
            for err_msg in err_msgs:
                flash(err_msg, category='danger')
    return render_template('register.html', form=form)


@app.route('/login', methods=['GET', 'POST'])
def login_page():
    form = LoginForm()
    if form.validate_on_submit():
        attempted_user = User.query.filter_by(username=form.username.data).first()
        if attempted_user and attempted_user.check_password_correction(form.password.data):
            login_user(attempted_user)
            flash(f'Welcome back, {attempted_user.username}!', category='success')
            return redirect(url_for('market_page'))
        else:
            flash('Username and password do not match. Please try again.', category='danger')
    return render_template('login.html', form=form)


@app.route('/logout')
def logout_page():
    logout_user()
    flash('You have been logged out.', category='info')
    return redirect(url_for('home_page'))
