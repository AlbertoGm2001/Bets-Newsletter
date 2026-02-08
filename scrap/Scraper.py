import undetected_chromedriver as uc
from utils.FlashScoreSeeds import seeds
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
class FlashScoreScraper:
    def __init__(self,
                seeds=seeds):
        self.driver = uc.Chrome(version_main=144)
        self.seeds = seeds
        self.wait= WebDriverWait(self.driver, 10)


    def scrape_league(self,seed):
        self.driver.get(seed)
        #Ve a 'Clasificación'
        
        # self.wait.until(EC.presence_of_element_located((By.ID,'table__cell'))) 
        results_div=self.driver.find_element(By.CLASS_NAME,"table__cell")
        breakpoint()
if __name__ == '__main__':
    scraper = FlashScoreScraper()
    scraper.scrape_league(seeds[0])
    