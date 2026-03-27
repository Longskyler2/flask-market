from market import app, db
from market.models import Item

with app.app_context():
    db.create_all()
    # Seed initial market items if the table is empty
    if not Item.query.first():
        seed_items = [
            Item(name='Phone', barcode='234567890', price=500,
                 description='A sleek smartphone with a high-resolution display and fast processor.',
                 image_filename='phone.jpeg'),
            Item(name='Laptop', barcode='345678901', price=900,
                 description='A powerful laptop suitable for work, gaming, and creative projects.',
                 image_filename='laptop.jpeg'),
            Item(name='Keyboard', barcode='456789012', price=150,
                 description='A mechanical keyboard with tactile switches for a satisfying typing experience.',
                 image_filename='keyboard.jpeg'),
            Item(name='Headset', barcode='567890123', price=250,
                 description='A premium over-ear headset with noise cancellation and crystal-clear audio.',
                 image_filename='headset.jpeg'),
            Item(name='Smartwatch', barcode='678901234', price=400,
                 description='A feature-rich smartwatch with fitness tracking, notifications, and a sleek design.',
                 image_filename='smartwatch.jpeg'),
        ]
        db.session.add_all(seed_items)
        db.session.commit()

if __name__ == '__main__':
    app.run(debug=True)
