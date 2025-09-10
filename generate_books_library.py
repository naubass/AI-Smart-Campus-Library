import pandas as pd
import random
from datetime import datetime, timedelta

NUM_BOOKS = 1000
NUM_BORROWS = 50000
NUM_SEEDS = 42
random.seed(NUM_SEEDS)

# Generate book data
def generate_books():
    catergories = {
        "Fiksi": ["Roman", "Novelle", "Kortprosa", "Drama", "Science Fiction", "Fantasy", "Mystery", "Thriller"],
        "Non-Fiksi": ["Biografi", "Memoar", "Esai", "Sejarah", "Sains", "Teknologi", "Self-Help", "Bisnis"],
        "Teknologi": ["Pemrograman", "Jaringan", "Keamanan Siber", "Pengembangan Web", "Kecerdasan Buatan", "Data Science"],
        "Seni & Desain": ["Fotografi", "Desain Grafis", "Arsitektur", "Seni Rupa", "Mode", "Ilustrasi"],
    }

    tittle_templates = [
        "The {adjective} {noun}",
        "{noun} of the {adjective} {place}",
        "A {adjective} Journey to {place}",
        "The {noun} Chronicles",
        "{adjective} {noun}: A {place} Story",
        "Beyond the {adjective} {place}",
        "The {noun} and the {adjective} {place}",
        "In the {adjective} {place}",
        "The Future of {technology}",
        "The art of {art_form}",
    ]

    first_names = ["Doni", "Sari", "Budi", "Ani", "Rina", "Joko", "Maya", "Agus", "Lina", "Tono",
                   "Rudi", "Dewi", "Eka", "Fajar", "Gina", "Hadi", "Indah", "Juni", "Kiki"]
    last_names = ["Santoso", "Wijaya", "Pratama", "Sari", "Kusuma", "Putra", "Lestari", "Hidayat", 
                  "Nugroho", "Wulandari", "Ramadhan", "Saputra", "Yulianto", "Fauzi", "Sutanto"]
    
    # generate book data
    books = []
    for i in range(NUM_BOOKS):
        category = random.choice(list(catergories.keys()))
        subcategory = random.choice(catergories[category])
        
        adjective = random.choice(["Dark", "Bright", "Mysterious", "Enchanted", "Silent", "Loud", "Ancient", "Futuristic"])
        noun = random.choice(["Forest", "City", "Ocean", "Mountain", "Desert", "River", "Sky", "Star"])
        place = random.choice(["Dreams", "Shadows", "Light", "Time", "Destiny", "Secrets"])
        technology = random.choice(["AI", "Blockchain", "Quantum Computing", "Cybersecurity", "IoT"])
        art_form = random.choice(["Photography", "Graphic Design", "Architecture", "Painting", "Fashion"])
        
        title_template = random.choice(tittle_templates)
        title = title_template.format(adjective=adjective, noun=noun, place=place, technology=technology, art_form=art_form)
        
        author = f"{random.choice(first_names)} {random.choice(last_names)}"
        year_published = random.randint(1980, 2023)
        isbn = f"{random.randint(1000000000000, 9999999999999)}"
        
        books.append({
            "book_id": i + 1,
            "title": title,
            "author": author,
            "year_published": year_published,
            "category": category,
            "subcategory": subcategory,
            "isbn": isbn
        })
    
    # generate borrow data
    start_date = datetime.now().date() - timedelta(days=365*2)
    user_dept = ["HR", "Finance", "IT", "Marketing", "Sales", "Operations", "R&D", "Customer Service", "Student", "Faculty"]
    combined_data = []
    for i in range(NUM_BORROWS):
        book = random.choice(books)
        user_id = random.randint(1, 300)
        borrow_names = [f"{random.choice(first_names)} {random.choice(last_names)}" for _ in range(300)]
        user_name = borrow_names[user_id - 1]
        user_department = random.choice(user_dept)
        borrow_date = start_date + timedelta(days=random.randint(0, 365*2))
        return_date = borrow_date + timedelta(days=random.randint(1, 30))
        if random.random() < 0.1:  # 10% chance the book is not returned yet
            return_date = None
        
        combined_data.append({
            "borrow_id": i + 1,
            "book_id": book["book_id"],
            "user_id": user_id,
            "user_name": user_name,
            "user_department": user_department,
            "borrow_date": borrow_date,
            "return_date": return_date
        })

    borrows_df = pd.DataFrame(combined_data)
    borrows_df.to_csv("borrows.csv", index=False)

    books_df = pd.DataFrame(books)
    books_df.to_csv("books.csv", index=False)

    print("Books and borrows data generated and saved to books.csv and borrows.csv")

def generate_holidays():
    # Generate holiday data
    holidays = {
        "2022-01-01": "New Year's Day",
        "2022-02-01": "Chinese New Year",
        "2022-03-11": "Nyepi",
        "2022-04-15": "Good Friday",
        "2022-05-01": "Labor Day",
        "2022-05-26": "Ascension Day",
        "2022-06-01": "Pancasila Day",
        "2022-07-10": "Eid al-Adha",
        "2022-08-17": "Independence Day",
        "2022-10-03": "Maulid Nabi",
        "2022-12-25": "Christmas Day",
        "2023-01-01": "New Year's Day",
        "2023-01-22": "Chinese New Year",
        "2023-03-22": "Nyepi",
        "2023-04-07": "Good Friday",
        "2023-05-01": "Labor Day",
        "2023-05-18": "Ascension Day",
        "2023-06-01": "Pancasila Day",
        "2023-06-29": "Eid al-Adha",
        "2023-08-17": "Independence Day",
        "2023-09-28": "Maulid Nabi",
        "2023-12-25": "Christmas Day"
    }

    exam_periods = {
        "2022-01-10 to 2022-01-20": "Midterm Exams",
        "2022-06-10 to 2022-06-20": "Final Exams",
        "2023-01-10 to 2023-01-20": "Midterm Exams",
        "2023-06-10 to 2023-06-20": "Final Exams"
    }

    holiday_data = []
    for date, name in holidays.items():
        holiday_data.append({
            "date": date,
            "holiday_name": name,
            "type": "Public Holiday"
        })
    for period, name in exam_periods.items():
        holiday_data.append({
            "date": period,
            "holiday_name": name,
            "type": "Exam Period"
        })
    
    holidays_df = pd.DataFrame(holiday_data)
    holidays_df.to_csv("holidays.csv", index=False)

    print("Holidays data generated and saved to holidays.csv")


if __name__ == "__main__":
    generate_books()
    generate_holidays()
