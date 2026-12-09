class MuseScoreProjectPage:
    def __init__(self, page):
        self.page = page


    # logo test
    def header_title(self):
        different_button = self.page.locator("[id='Tools']")
        different_button.click()
        title_musescore = self.page.locator("[href='https://musescore.com/']")
        title_musescore.click()

    # search block test
    def search(self):
        search_block = self.page.locator("[class='smrx_ hPxmF lGdNP']")
        search_block.click()
        search_block.fill("idea 22")
        on_search = self.page.get_by_role("button", name="Search")
        on_search.click()



    # choosing a filter test
    def filters(self):
        choose_filter = self.page.locator("[id='2']")
        choose_filter.click()


    # login button test
    def login(self):
        login_button = self.page.get_by_role("button", name="Log in")
        login_button.click()


    # free trial button test
    def free_trial(self):
        free_trial_experience = self.page.get_by_role("link", name="Start Free Trial")
        free_trial_experience.click()























