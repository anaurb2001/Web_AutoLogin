# 🤖 Selenium Login Automation Test

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Selenium](https://img.shields.io/badge/Selenium-Automation-green)
![Test Automation](https://img.shields.io/badge/Test-Automation-orange)

A simple *automated login test using Selenium WebDriver in Python*.  
The script automatically opens a browser, performs a login operation on a test website, and verifies whether the login was successful.

This project demonstrates *basic web automation and UI testing techniques*, including element selection, user input simulation, and validation of expected results.

---

# 📖 Project Overview

This automation script performs a *login test* on the demo website:

https://the-internet.herokuapp.com/login

The script performs the following actions:

1. Launches a Chrome browser using Selenium WebDriver  
2. Opens the login page  
3. Locates the username, password, and login button elements  
4. Enters valid credentials automatically  
5. Clicks the login button  
6. Verifies whether the login was successful by checking the URL  

If the login succeeds, the script prints *"TEST REUSIT"*.  
Otherwise, it prints *"TEST Esuat"*.

This project is a good introduction to *UI test automation using Selenium with Python*.

---

# 🚀 Features

✔ Automated browser control with *Selenium WebDriver*  
✔ Automated login simulation  
✔ Element selection using *ID and CSS selectors*  
✔ Simple validation logic based on URL verification  
✔ Basic exception handling for runtime errors  

---

# 🛠 Technologies Used

| Technology | Purpose |
|------------|--------|
| Python 3.12+ | Programming language |
| Selenium | Browser automation |
| ChromeDriver | WebDriver for Google Chrome |
| Time | Execution delays |

---

# ⚙️ Installation

## 1️⃣ Clone the repository

bash
git clone https://github.com/YOUR_USERNAME/selenium-login-test.git
cd selenium-login-test


---

## 2️⃣ Install dependencies

bash
pip install selenium


---

## 3️⃣ Install ChromeDriver

Download ChromeDriver compatible with your Chrome version:

https://chromedriver.chromium.org/

Make sure ChromeDriver is available in your system PATH.

---

# ▶️ Usage

Run the script with Python:

bash
python login_test.py


The script will:

1. Open a Chrome browser  
2. Navigate to the login page  
3. Enter credentials automatically  
4. Attempt to log in  
5. Display the test result in the terminal  

---

# 📂 Project Structure


selenium-login-test
│
├── login_test.py     # Selenium automation script
└── README.md         # Project documentation


---

# 🧪 Test Scenario

| Step | Action |
|-----|------|
| 1 | Open login page |
| 2 | Locate username field |
| 3 | Locate password field |
| 4 | Enter credentials |
| 5 | Click login |
| 6 | Validate successful login |

---

# 📌 Possible Improvements

- Add *explicit waits instead of time.sleep()*
- Implement *PyTest integration*
- Add *multiple test scenarios*
- Capture *screenshots on test failure*
- Implement *Page Object Model (POM)*

---

# 👨‍💻 Author

Created as a *practice project for learning Selenium and Python test automation*.