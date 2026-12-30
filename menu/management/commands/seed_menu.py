from django.core.management.base import BaseCommand
from django.db import transaction

from authen.models import User
from menu.models import GenderType, MenuItem, UserInfo

DEMO_EMAIL = "demo@gmail.com"
DEMO_PASSWORD = "password"

MENU_ITEMS = [
    {
        "name": "Steak Diane",
        "category": "From the Grill",
        "price": "44.00",
        "description": "Seared beef steak finished with brandy, mustard, and a silky cream sauce.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/vussxq1511882648.jpg",
    },
    {
        "name": "Asado Argentino",
        "category": "From the Grill",
        "price": "58.00",
        "is_chef_special": True,
        "description": "Beef cuts grilled slowly over wood embers, served with chimichurri.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/kgfh3q1763075438.jpg",
    },
    {
        "name": "Adana Kebab",
        "category": "From the Grill",
        "price": "29.00",
        "description": "Hand-minced lamb skewers with chili and red pepper, charred over open flame.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/04axct1763793018.jpg",
    },
    {
        "name": "Chilli Ginger Lamb Chops",
        "category": "From the Grill",
        "price": "46.00",
        "is_chef_special": True,
        "description": "Lamb chops marinated in chili and fresh ginger, grilled medium-rare.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/8xuvhj1763794991.jpg",
    },
    {
        "name": "Lemongrass Grilled Pork",
        "category": "From the Grill",
        "price": "27.00",
        "description": "Lemongrass-marinated pork grilled over charcoal with herbs and nuoc cham.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/qqwypw1504642429.jpg",
    },
    {
        "name": "Bai Sach Chrouk",
        "category": "From the Grill",
        "price": "24.00",
        "description": "Coconut-marinated grilled pork with rice, pickles, and a fried egg.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/f0cdwk1782688162.jpg",
    },
    {
        "name": "Red Curry Chicken Skewers",
        "category": "From the Grill",
        "price": "23.00",
        "description": "Chicken thigh skewers brushed with red curry and grilled until charred.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/prjve31763486864.jpg",
    },
    {
        "name": "Lamb Souvlaki",
        "category": "From the Grill",
        "price": "26.00",
        "description": "Lemon and oregano marinated lamb skewers with warm pita and tzatziki.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/rjhf741585564676.jpg",
    },
    {
        "name": "Grill House Burger",
        "category": "From the Grill",
        "price": "19.00",
        "description": "Flame-grilled beef patty with cheese, beetroot, egg, and house sauce.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/44bzep1761848278.jpg",
    },
    {
        "name": "Lamb Kofta Burger",
        "category": "From the Grill",
        "price": "20.00",
        "description": "Spiced lamb kofta patty grilled and stacked with yogurt and fresh herbs.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/lgmnff1763789847.jpg",
    },
    {
        "name": "Slow-Braised Beef Brisket",
        "category": "BBQ & Smoke",
        "price": "39.00",
        "is_chef_special": True,
        "description": "Brisket cooked low and slow until it falls apart, with a rich pan sauce.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/ursuup1487348423.jpg",
    },
    {
        "name": "Spiced Slow-Cooked Pork Belly",
        "category": "BBQ & Smoke",
        "price": "34.00",
        "description": "Pork belly slow-cooked with warm spices until tender, finished with a crisp edge.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/t1hg8s1780087329.jpg",
    },
    {
        "name": "BBQ Pulled Pork Sandwich",
        "category": "BBQ & Smoke",
        "price": "18.00",
        "description": "Smoky pulled pork in tangy barbecue sauce on a toasted bun.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/atd5sh1583188467.jpg",
    },
    {
        "name": "BBQ Lamb with Tzatziki",
        "category": "BBQ & Smoke",
        "price": "33.00",
        "description": "Barbecued lamb over roasted aubergine with cool tzatziki.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/ampz9v1763787134.jpg",
    },
    {
        "name": "Smoky Crispy Wings",
        "category": "BBQ & Smoke",
        "price": "16.00",
        "description": "Extra crispy wings tossed in smoky barbecue glaze.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/feh9k21784665694.jpg",
    },
    {
        "name": "Cumin Lemon Wings",
        "category": "BBQ & Smoke",
        "price": "16.00",
        "description": "Wings roasted with cumin, lemon, and garlic.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/4hzyvq1763792564.jpg",
    },
    {
        "name": "Cevapi Sausages",
        "category": "BBQ & Smoke",
        "price": "21.00",
        "description": "Grilled Balkan beef sausages with onion, ajvar, and flatbread.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/vc08jn1628769553.jpg",
    },
    {
        "name": "Seared Foie Gras",
        "category": "Appetizers",
        "price": "28.00",
        "is_chef_special": True,
        "description": "Pan-seared foie gras with brioche toast, fig compote, and a port wine reduction.",
        "image_upload_url": "https://images.unsplash.com/photo-1758972574371-57cf8c42bae8?w=1200&h=900&fit=crop&auto=format&q=80",
    },
    {
        "name": "Beef Carpaccio",
        "category": "Appetizers",
        "price": "22.00",
        "description": "Thinly sliced tenderloin with arugula, shaved parmesan, and truffle oil.",
        "image_upload_url": "https://images.unsplash.com/photo-1577357573416-3abf4ac6ff9e?w=1200&h=900&fit=crop&auto=format&q=80",
    },
    {
        "name": "Escargots de Bourgogne",
        "category": "Appetizers",
        "price": "19.00",
        "description": "Snails baked in garlic herb butter, served with a toasted baguette.",
        "image_upload_url": "https://images.unsplash.com/photo-1715018890921-30c621ced2a2?w=1200&h=900&fit=crop&auto=format&q=80",
    },
    {
        "name": "Tuna Tartare",
        "category": "Appetizers",
        "price": "24.00",
        "description": "Yellowfin tuna with avocado, citrus, and a sesame tuile.",
        "image_upload_url": "https://images.unsplash.com/photo-1779635593350-47a648e174ce?w=1200&h=900&fit=crop&auto=format&q=80",
    },
    {
        "name": "French Onion Soup",
        "category": "Soups & Salads",
        "price": "14.00",
        "description": "Caramelized onions in a rich broth, topped with a gruyère crouton.",
        "image_upload_url": "https://images.unsplash.com/photo-1768295982465-ffc2f48e63f4?w=1200&h=900&fit=crop&auto=format&q=80",
    },
    {
        "name": "Lobster Bisque",
        "category": "Soups & Salads",
        "price": "18.00",
        "is_chef_special": True,
        "description": "Cognac cream bisque finished with chive oil.",
        "image_upload_url": "https://images.unsplash.com/photo-1778104682844-63bf9bf4f3a5?w=1200&h=900&fit=crop&auto=format&q=80",
    },
    {
        "name": "Heirloom Beet Salad",
        "category": "Soups & Salads",
        "price": "16.00",
        "description": "Roasted beets with goat cheese, candied walnuts, and sherry vinaigrette.",
        "image_upload_url": "https://images.unsplash.com/photo-1765100022784-5e72b418d34b?w=1200&h=900&fit=crop&auto=format&q=80",
    },
    {
        "name": "Burrata Caprese",
        "category": "Soups & Salads",
        "price": "17.00",
        "description": "Heirloom tomatoes and burrata with basil oil and aged balsamic.",
        "image_upload_url": "https://images.unsplash.com/photo-1760023570385-ee484f7076b3?w=1200&h=900&fit=crop&auto=format&q=80",
    },
    {
        "name": "Filet Mignon",
        "category": "Main Courses",
        "price": "52.00",
        "is_chef_special": True,
        "description": "8oz center-cut filet with red wine jus, potato gratin, and seasonal vegetables.",
        "image_upload_url": "https://images.unsplash.com/photo-1694345598429-00511c301452?w=1200&h=900&fit=crop&auto=format&q=80",
    },
    {
        "name": "Pan-Seared Duck Breast",
        "category": "Main Courses",
        "price": "44.00",
        "description": "Duck breast with cherry gastrique and a wild rice pilaf.",
        "image_upload_url": "https://images.unsplash.com/photo-1774921677530-9031f1ea00ec?w=1200&h=900&fit=crop&auto=format&q=80",
    },
    {
        "name": "Chilean Sea Bass",
        "category": "Main Courses",
        "price": "46.00",
        "description": "Saffron beurre blanc with fennel confit.",
        "image_upload_url": "https://images.unsplash.com/photo-1646658102675-e3647eb64d37?w=1200&h=900&fit=crop&auto=format&q=80",
    },
    {
        "name": "Rack of Lamb",
        "category": "Main Courses",
        "price": "48.00",
        "description": "Herb-crusted lamb with rosemary jus and ratatouille.",
        "image_upload_url": "https://images.unsplash.com/photo-1761983723667-99c7fd98af53?w=1200&h=900&fit=crop&auto=format&q=80",
    },
    {
        "name": "Lobster Thermidor",
        "category": "Main Courses",
        "price": "58.00",
        "is_chef_special": True,
        "description": "Butter-poached lobster in a gruyère gratin.",
        "image_upload_url": "https://images.unsplash.com/photo-1775204109618-3fd68eb8f2a6?w=1200&h=900&fit=crop&auto=format&q=80",
    },
    {
        "name": "Wild Mushroom Risotto",
        "category": "Main Courses",
        "price": "32.00",
        "description": "Truffle and parmesan risotto finished with white wine. Vegetarian.",
        "image_upload_url": "https://images.unsplash.com/photo-1723476662512-6abc972f1167?w=1200&h=900&fit=crop&auto=format&q=80",
    },
    {
        "name": "Coq au Vin",
        "category": "Main Courses",
        "price": "36.00",
        "description": "Chicken braised in red wine with pearl onions and lardons.",
        "image_upload_url": "https://images.unsplash.com/photo-1689860892307-7db54ab276ba?w=1200&h=900&fit=crop&auto=format&q=80",
    },
    {
        "name": "Crème Brûlée",
        "category": "Desserts",
        "price": "14.00",
        "description": "Vanilla bean custard with a caramelized sugar crust.",
        "image_upload_url": "https://images.unsplash.com/photo-1779094543236-6c64b71ae14e?w=1200&h=900&fit=crop&auto=format&q=80",
    },
    {
        "name": "Chocolate Soufflé",
        "category": "Desserts",
        "price": "16.00",
        "is_chef_special": True,
        "description": "Dark chocolate soufflé served with vanilla anglaise.",
        "image_upload_url": "https://images.unsplash.com/photo-1762631883812-b8c598d70449?w=1200&h=900&fit=crop&auto=format&q=80",
    },
    {
        "name": "Tarte Tatin",
        "category": "Desserts",
        "price": "14.00",
        "description": "Caramelized apple tart with crème fraîche.",
        "image_upload_url": "https://images.unsplash.com/photo-1519915028121-7d3463d20b13?w=1200&h=900&fit=crop&auto=format&q=80",
    },
    {
        "name": "Paris-Brest",
        "category": "Desserts",
        "price": "15.00",
        "description": "Choux pastry filled with praline cream.",
        "image_upload_url": "https://images.unsplash.com/photo-1761637604739-790197a32073?w=1200&h=900&fit=crop&auto=format&q=80",
    },
    {
        "name": "Chef's Weekday Lunch Combo",
        "category": "Combos & Set Menus",
        "price": "38.00",
        "description": "Soup or salad, a main course of the day, and coffee. Served Tuesday–Friday until 3pm.",
        "image_upload_url": "https://images.unsplash.com/photo-1694345598429-00511c301452?w=1200&h=900&fit=crop&auto=format&q=80",
    },
    {
        "name": "Pre-Theater 3-Course Menu",
        "category": "Combos & Set Menus",
        "price": "65.00",
        "is_chef_special": True,
        "description": "Chef's choice starter, main, and dessert, served promptly for an early evening out.",
        "image_upload_url": "https://images.unsplash.com/photo-1577357573416-3abf4ac6ff9e?w=1200&h=900&fit=crop&auto=format&q=80",
    },
    {
        "name": "Sunday Family Set",
        "category": "Combos & Set Menus",
        "price": "95.00",
        "description": "Shared starters, a whole roasted main, and dessert to share. Serves two.",
        "image_upload_url": "https://images.unsplash.com/photo-1761983723667-99c7fd98af53?w=1200&h=900&fit=crop&auto=format&q=80",
    },
    {
        "name": "Tasting Menu for Two",
        "category": "Combos & Set Menus",
        "price": "180.00",
        "is_chef_special": True,
        "description": "Five courses built around what's best this week, with wine pairing suggestions for the table.",
        "image_upload_url": "https://images.unsplash.com/photo-1758972574371-57cf8c42bae8?w=1200&h=900&fit=crop&auto=format&q=80",
    },
    {
        "name": "Sommelier's Red Wine Pairing",
        "category": "Beverages",
        "price": "18.00",
        "description": "A glass selected by our sommelier to complement your meal.",
        "image_upload_url": "https://images.unsplash.com/photo-1474722883778-792e7990302f?w=1200&h=900&fit=crop&auto=format&q=80",
    },
    {
        "name": "Sommelier's White Wine Pairing",
        "category": "Beverages",
        "price": "16.00",
        "description": "A glass selected by our sommelier to complement your meal.",
        "image_upload_url": "https://images.unsplash.com/photo-1585553616435-2dc0a54e271d?w=1200&h=900&fit=crop&auto=format&q=80",
    },
    {
        "name": "Espresso",
        "category": "Beverages",
        "price": "6.00",
        "description": "Double shot of single-origin espresso.",
        "image_upload_url": "https://images.unsplash.com/photo-1616388761741-a5936c6f61f6?w=1200&h=900&fit=crop&auto=format&q=80",
    },
    {
        "name": "French Press Coffee",
        "category": "Beverages",
        "price": "7.00",
        "description": "Freshly ground beans, brewed to order.",
        "image_upload_url": "https://images.unsplash.com/photo-1708127368781-cd5f069a90a5?w=1200&h=900&fit=crop&auto=format&q=80",
    },
    {
        "name": "Baked Brie with Sorrel Jam",
        "category": "Appetizers",
        "price": "18.00",
        "description": "Warm baked brie with tart sorrel jam and toasted sourdough.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/fg7d641784666908.jpg",
    },
    {
        "name": "Gambas al Ajillo",
        "category": "Appetizers",
        "price": "21.00",
        "description": "Prawns sizzled in garlic, chili, and olive oil, served with grilled bread.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/ze8uwg1763196123.jpg",
    },
    {
        "name": "Crispy Calamari",
        "category": "Appetizers",
        "price": "17.00",
        "description": "Lightly battered calamari with lemon aioli and charred lemon.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/yhi46r1763330279.jpg",
    },
    {
        "name": "Chicken Liver Pâté",
        "category": "Appetizers",
        "price": "16.00",
        "description": "Silky chicken liver pâté with cornichons, onion jam, and toasted brioche.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/hob03q1780264260.jpg",
    },
    {
        "name": "New England Clam Chowder",
        "category": "Soups & Salads",
        "price": "15.00",
        "description": "Creamy chowder with tender clams, potatoes, and smoked bacon.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/rvtvuw1511190488.jpg",
    },
    {
        "name": "Chilled Gazpacho",
        "category": "Soups & Salads",
        "price": "12.00",
        "description": "Cold tomato and cucumber soup finished with sherry vinegar and olive oil.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/h5qmn31763304965.jpg",
    },
    {
        "name": "Chicken Quinoa Greek Salad",
        "category": "Soups & Salads",
        "price": "19.00",
        "description": "Grilled chicken, quinoa, olives, cucumber, tomato, and feta with oregano dressing.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/k29viq1585565980.jpg",
    },
    {
        "name": "Beef Wellington",
        "category": "Main Courses",
        "price": "62.00",
        "is_chef_special": True,
        "description": "Tenderloin wrapped in mushroom duxelles and golden puff pastry with red wine jus.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/vvpprx1487325699.jpg",
    },
    {
        "name": "Beef Bourguignon",
        "category": "Main Courses",
        "price": "38.00",
        "description": "Beef slow-braised in Burgundy wine with pearl onions, bacon, and mushrooms.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/vtqxtu1511784197.jpg",
    },
    {
        "name": "Spaghetti alla Carbonara",
        "category": "Main Courses",
        "price": "28.00",
        "description": "Spaghetti with guanciale, egg yolk, pecorino romano, and black pepper.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/llcbn01574260722.jpg",
    },
    {
        "name": "Venetian Duck Ragù",
        "category": "Main Courses",
        "price": "32.00",
        "description": "Slow-cooked duck ragù tossed with bigoli pasta and parmesan.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/qvrwpt1511181864.jpg",
    },
    {
        "name": "Classic Lasagne",
        "category": "Main Courses",
        "price": "27.00",
        "description": "Layers of beef ragù, béchamel, and pasta baked until golden.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/wtsvxx1511296896.jpg",
    },
    {
        "name": "Fish Pie",
        "category": "Main Courses",
        "price": "31.00",
        "description": "Salmon, cod, and prawns in a creamy sauce under buttery mashed potato.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/ysxwuq1487323065.jpg",
    },
    {
        "name": "Apple Frangipane Tart",
        "category": "Desserts",
        "price": "14.00",
        "description": "Almond frangipane tart with caramelized apples and crème fraîche.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/wxywrq1468235067.jpg",
    },
    {
        "name": "Bakewell Tart",
        "category": "Desserts",
        "price": "13.00",
        "description": "Shortcrust tart with raspberry jam and almond sponge, topped with icing.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/wyrqqq1468233628.jpg",
    },
    {
        "name": "Bread and Butter Pudding",
        "category": "Desserts",
        "price": "12.00",
        "description": "Warm custard-soaked brioche pudding with vanilla cream.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/xqwwpy1483908697.jpg",
    },
    {
        "name": "Blackberry Fool",
        "category": "Desserts",
        "price": "11.00",
        "description": "Whipped cream folded through crushed blackberries, served chilled.",
        "image_upload_url": "https://www.themealdb.com/images/media/meals/rpvptu1511641092.jpg",
    },
    {
        "name": "Rich Hot Chocolate",
        "category": "Beverages",
        "price": "8.00",
        "description": "Dark hot chocolate topped with whipped cream and shaved chocolate.",
        "image_upload_url": "https://www.thecocktaildb.com/images/media/drink/0lrmjp1487603166.jpg",
    },
    {
        "name": "Iced Coffee",
        "category": "Beverages",
        "price": "6.00",
        "description": "Cold-brewed coffee over ice with a splash of cream.",
        "image_upload_url": "https://www.thecocktaildb.com/images/media/drink/ytprxy1454513855.jpg",
    },
    {
        "name": "Apple Berry Smoothie",
        "category": "Beverages",
        "price": "9.00",
        "description": "Apple and mixed berries blended smooth and served cold.",
        "image_upload_url": "https://www.thecocktaildb.com/images/media/drink/xwqvur1468876473.jpg",
    },
    {
        "name": "Fruit Cooler",
        "category": "Beverages",
        "price": "7.00",
        "description": "Sparkling blend of seasonal fruit juices over crushed ice.",
        "image_upload_url": "https://www.thecocktaildb.com/images/media/drink/i3tfn31484430499.jpg",
    },
]


class Command(BaseCommand):
    help = "Seed the sample menu and demo user once. Safe to run repeatedly."

    @transaction.atomic
    def handle(self, *args, **options):
        self.seed_menu()
        self.seed_demo_user()

    def seed_menu(self):
        if MenuItem.objects.exists():
            self.stdout.write("Menu already seeded, skipping.")
            return

        MenuItem.objects.bulk_create(
            MenuItem(
                name=item["name"],
                category=item["category"],
                price=item["price"],
                is_chef_special=item.get("is_chef_special", False),
                description=item["description"],
                image_upload_url=item.get("image_upload_url", ""),
            )
            for item in MENU_ITEMS
        )
        self.stdout.write(self.style.SUCCESS(f"Seeded {len(MENU_ITEMS)} menu items."))

    def seed_demo_user(self):
        if User.objects.filter(email=DEMO_EMAIL).exists():
            self.stdout.write("Demo user already exists, skipping.")
            return

        user = User.objects.create_user(username="demo", email=DEMO_EMAIL, password=DEMO_PASSWORD)
        UserInfo.objects.create(
            user=user,
            firstname="Demo",
            lastname="User",
            gender=GenderType.NONE,
            email=DEMO_EMAIL,
            phone="0000000000",
        )
        self.stdout.write(self.style.SUCCESS(f"Created demo user {DEMO_EMAIL}."))
