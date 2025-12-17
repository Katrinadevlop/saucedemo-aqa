from selenium import webdriver
from selenium.webdriver.chrome.service import Service

def main() -> None:
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,720")

    driver = webdriver.Chrome(
        options=options,
    )
    driver.get("https://www.saucedemo.com")
    print("TITLE:", driver.title)
    driver.quit()
    print("OK")


if __name__ == "__main__":
    main()
