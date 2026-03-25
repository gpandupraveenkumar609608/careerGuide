from flask import Flask, render_template

app = Flask(__name__)

# ---------------- HOME ----------------
@app.route("/")
def home():
    return render_template("welcome.html")


# ---------------- CLASS PAGE ----------------
@app.route("/class")
def select_class():
    return render_template("class.html")


# ---------------- COURSES ----------------
@app.route("/courses/<stream>")
def courses(stream):

    data = {
        "10th": ["Intermediate", "Diploma", "ITI"],

        "Intermediate": ["MPC", "BiPC", "CEC"],
        "MPC": ["BTech", "BSc"],
        "BiPC": ["MBBS", "BDS", "Pharmacy"],
        "CEC": ["BCom", "BA", "BBA"],

        "Diploma": ["Polytechnic", "Engineering Diploma"],
        "ITI": ["Electrician", "Fitter", "Welder"]
    }

    return render_template("courses.html",
                           stream=stream,
                           options=data.get(stream, []))


# ---------------- INFO ----------------
info_data = {
    "MPC": {
        "subjects": ["Mathematics", "Physics", "Chemistry"],
        "exams": [
            {"name": "JEE Main", "use": "NITs", "colleges": ["NIT Trichy"]},
            {"name": "JEE Advanced", "use": "IITs", "colleges": ["IIT Bombay"]}
        ]
    },
    "BiPC": {
        "subjects": ["Biology", "Physics", "Chemistry"],
        "exams": [
            {"name": "NEET", "use": "MBBS", "colleges": ["AIIMS"]}
        ]
    },
    "CEC": {
        "subjects": ["Commerce", "Economics"],
        "exams": [
            {"name": "CA Foundation", "use": "CA", "colleges": ["ICAI"]}
        ]
    }
}

@app.route("/info/<stream>")
def info(stream):
    return render_template("info.html",
                           stream=stream,
                           data=info_data.get(stream, {"subjects": [], "exams": []}))


# ---------------- SPECIALIZATION ----------------
@app.route("/specialization/<stream>")
def specialization(stream):

    data = {
        "MPC": ["BTech", "BSc"],
        "BiPC": ["MBBS", "BDS", "Pharmacy"],
        "CEC": ["BCom", "BA", "BBA"]
    }

    return render_template("specialization.html",
                           branch=stream,
                           options=data.get(stream, []))


# ---------------- BRANCHES ----------------
@app.route("/branches/<course>")
def branches(course):

    data = {
        "BTech": ["CSE", "ECE", "Mechanical", "Civil"],
        "BSc": ["Physics", "Maths", "Computer Science"],
        "MBBS": ["General Medicine"],
        "BCom": ["Finance", "Accounting"]
    }

    return render_template("branches.html",
                           course=course,
                           options=data.get(course, []))


# ---------------- FINAL SPECIALIZATION ----------------
@app.route("/final/<branch>")
def final(branch):

    data = {
        # BTech
        "CSE": ["AIML", "Cyber Security", "Data Science"],
        "ECE": ["Embedded Systems", "VLSI"],
        "Mechanical": ["Robotics", "Automobile"],
        "Civil": ["Structural", "Construction"],

        # BSc 🔥
        "Physics": ["Astrophysics", "Quantum Physics"],
        "Maths": ["Data Analytics", "Statistics"],
        "Computer Science": ["Software Developer", "Data Analyst"]
    }

    return render_template("final.html",
                           branch=branch,
                           options=data.get(branch, []))


# ---------------- DETAILS DATA ----------------
details_data = {

    # BTech Careers
    "AIML": {
        "description": "AI & ML builds smart systems.",
        "skills": ["Python", "ML", "Deep Learning"],
        "jobs": ["AI Engineer", "Data Scientist"],
        "salary_india": "₹5 – ₹30 LPA",
        "salary_foreign": "$80k+",
        "companies": ["Google", "Amazon"],
        "future": "Top future field",
        "start": "Learn Python + ML"
    },

    "Cyber Security": {
        "description": "Protects systems from hackers.",
        "skills": ["Networking", "Ethical Hacking"],
        "jobs": ["Security Analyst"],
        "salary_india": "₹5 – ₹25 LPA",
        "salary_foreign": "$90k+",
        "companies": ["Cisco", "IBM"],
        "future": "High demand",
        "start": "Learn security tools"
    },

    "Data Science": {
        "description": "Analyze data for decisions.",
        "skills": ["Python", "Statistics"],
        "jobs": ["Data Scientist"],
        "salary_india": "₹6 – ₹30 LPA",
        "salary_foreign": "$100k+",
        "companies": ["Meta", "Google"],
        "future": "Huge demand",
        "start": "Learn Python + data"
    },

    "Robotics": {
        "description": "Build intelligent machines.",
        "skills": ["Electronics", "Python"],
        "jobs": ["Robotics Engineer"],
        "salary_india": "₹4 – ₹18 LPA",
        "salary_foreign": "$80k+",
        "companies": ["Tesla"],
        "future": "Automation future",
        "start": "Learn electronics"
    },

    # BSc Careers 🔥
    "Astrophysics": {
        "description": "Study of space & universe.",
        "skills": ["Physics", "Maths"],
        "jobs": ["Scientist"],
        "salary_india": "₹5 – ₹15 LPA",
        "salary_foreign": "$70k+",
        "companies": ["ISRO"],
        "future": "Research field",
        "start": "Strong physics"
    },

    "Statistics": {
        "description": "Data & numbers analysis.",
        "skills": ["Maths", "Data"],
        "jobs": ["Statistician"],
        "salary_india": "₹4 – ₹20 LPA",
        "salary_foreign": "$80k+",
        "companies": ["Banks"],
        "future": "Data demand",
        "start": "Learn stats"
    },

    "Software Developer": {
        "description": "Build applications.",
        "skills": ["Coding"],
        "jobs": ["Developer"],
        "salary_india": "₹4 – ₹20 LPA",
        "salary_foreign": "$90k+",
        "companies": ["Google"],
        "future": "Evergreen",
        "start": "Learn coding"
    }
}


# ---------------- DETAILS ROUTE ----------------
@app.route("/details/<spec>")
def details(spec):

    return render_template("details.html",
                           spec=spec,
                           data=details_data.get(spec, {
                               "description": "No data",
                               "skills": [],
                               "jobs": [],
                               "salary_india": "",
                               "salary_foreign": "",
                               "companies": [],
                               "future": "",
                               "start": ""
                           }))

# ---------------- RECOMMEND PAGE ----------------
@app.route("/recommend")
def recommend_page():
    return render_template("recommend.html")


# ---------------- RECOMMEND RESULT ----------------
@app.route("/recommend/<interest>")
def recommend_result(interest):

    data = {

        "coding": {
            "flow": ["10th", "MPC", "BTech", "CSE", "AIML"],
            "skills": ["Programming", "Problem Solving", "Logic"],
            "jobs": ["Software Engineer", "AI Engineer", "Data Scientist"],
            "message": "Best for high salary tech careers 🚀"
        },

        "medical": {
            "flow": ["10th", "BiPC", "MBBS"],
            "skills": ["Biology Knowledge", "Patience"],
            "jobs": ["Doctor", "Surgeon"],
            "message": "Best for healthcare field 🏥"
        },

        "business": {
            "flow": ["10th", "CEC", "BCom", "MBA"],
            "skills": ["Communication", "Management"],
            "jobs": ["Manager", "Entrepreneur"],
            "message": "Best for business & finance 💼"
        },

        "engineering": {
            "flow": ["10th", "MPC", "BTech", "Core Branch"],
            "skills": ["Maths", "Technical Skills"],
            "jobs": ["Engineer"],
            "message": "Best for core engineering ⚙"
        }
    }

    result = data.get(interest)

    if not result:
        return "Invalid Interest"

    return render_template("result.html", data=result)
# ---------------- SEARCH CATEGORY --
@app.route("/search/<query>")
def search(query):

    q = query.lower().strip()

    data = {

        "engineering": ["Software Engineer", "Mechanical Engineer", "Civil Engineer", "AI Engineer"],

        "doctor": ["MBBS Doctor", "Surgeon", "Dentist", "Cardiologist"],

        "business": ["Entrepreneur", "CA", "Business Analyst", "Manager"],

        "government": ["IAS", "IPS", "Group 1 Officer", "Bank PO"],

        "army": ["Army Officer", "Navy Officer", "Air Force Pilot"]
    }

    # 🔥 SMART SEARCH
    if "engine" in q:
        roles = data["engineering"]

    elif "doctor" in q or "medical" in q:
        roles = data["doctor"]

    elif "business" in q or "finance" in q:
        roles = data["business"]

    elif "gov" in q or "upsc" in q:
        roles = data["government"]

    elif "army" in q or "defence" in q:
        roles = data["army"] 

    else:
        roles = []

    return render_template("search_results.html",
                           query=query,
                           roles=roles)
# ---------------- CAREER DETAILS ----------------
@app.route("/career/<role>")
def career(role):

    data = {

        "Software Engineer": {
            "path": ["10th", "MPC", "BTech", "CSE"],
            "skills": ["Programming", "DSA"],
            "salary_india": "₹5 – ₹30 LPA",
            "salary_foreign": "$80k+",
            "colleges": ["IITs", "NITs", "Top Private Colleges"],
            "future": "High demand worldwide"
        },

        "MBBS Doctor": {
            "path": ["10th", "BiPC", "MBBS"],
            "skills": ["Medical Knowledge"],
            "salary_india": "₹6 – ₹25 LPA",
            "salary_foreign": "$100k+",
            "colleges": ["AIIMS", "JIPMER"],
            "future": "Always demand"
        },

        "IAS": {
            "path": ["10th", "Any Stream", "Degree", "UPSC"],
            "skills": ["General Knowledge", "Leadership"],
            "salary_india": "₹8 – ₹20 LPA",
            "salary_foreign": "India Based",
            "colleges": ["Any Good College"],
            "future": "Top govt role"
        },

        "Army Officer": {
            "path": ["10th", "Intermediate", "NDA"],
            "skills": ["Fitness", "Discipline"],
            "salary_india": "₹6 – ₹15 LPA",
            "salary_foreign": "India Based",
            "colleges": ["NDA Academy"],
            "future": "Respectful career"
        }

    }

    info = data.get(role, {})

    return render_template("career.html",
                           role=role,
                           data=info)


# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True, port=5001)