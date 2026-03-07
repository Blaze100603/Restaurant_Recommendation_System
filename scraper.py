import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

def scrape_imdb_movies(year=2024, max_movies=50):
    """
    Scrape movie names and storylines from IMDb for a given year.
    """
    # Set up Selenium
    options = Options()
    options.add_argument("--headless")  # Run in headless mode
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    
    # IMDb search URL for movies of the year
    url = f"https://www.imdb.com/search/title/?year={year}&title_type=feature"
    driver.get(url)
    time.sleep(3)  # Wait for page to load
    
    movies = []
    movie_links = []
    
    # Find movie links on the page
    movie_elements = driver.find_elements(By.CSS_SELECTOR, "h3.lister-item-header a")
    for elem in movie_elements[:max_movies]:
        link = elem.get_attribute("href")
        movie_links.append(link)
    
    for link in movie_links:
        driver.get(link)
        time.sleep(2)
        
        # Get movie name
        try:
            title_elem = driver.find_element(By.CSS_SELECTOR, "h1[data-testid='hero__pageTitle'] span")
            movie_name = title_elem.text
        except:
            movie_name = "Unknown"
        
        # Get storyline
        storyline = ""
        try:
            # Go to plotsummary page
            plot_link = link.replace("/?ref_=sr_t", "/plotsummary/?ref_=tt_stry_pl")
            driver.get(plot_link)
            time.sleep(2)
            plot_elem = driver.find_element(By.CSS_SELECTOR, "div[data-testid='sub-section-synopsis'] p")
            storyline = plot_elem.text
        except:
            storyline = "No storyline available"
        
        movies.append({"Movie Name": movie_name, "Storyline": storyline})
        print(f"Scraped: {movie_name}")
    
    driver.quit()
    
    # Save to CSV
    df = pd.DataFrame(movies)
    df.to_csv("movies_2024.csv", index=False)
    print("Data saved to movies_2024.csv")

if __name__ == "__main__":
    scrape_imdb_movies()