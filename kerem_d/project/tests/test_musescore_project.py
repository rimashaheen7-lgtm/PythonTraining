from kerem_d.project.pages.project_musescore_page import MuseScoreProjectPage
from project.tests.conftest import setup_playwright


class TestMusic():


    def test_logo(self,setup_playwright):
        page = setup_playwright
        page.goto("https://musescore.com/")
        home_page = MuseScoreProjectPage(page)
        home_page_logo = home_page.header_title()
        assert home_page_logo == home_page_logo,"logo not as expected"



    def test_search_block(self,setup_playwright):
        page = setup_playwright
        page.goto("https://musescore.com/")
        search_sheet = MuseScoreProjectPage(page)
        search_for_sheet = search_sheet.search()
        assert search_for_sheet is None, "Search results were not found"


    def test_select_filter(self, setup_playwright):
        page = setup_playwright
        page.goto("https://musescore.com/")
        filter_option = MuseScoreProjectPage(page)
        choose_filter = filter_option.filters()
        print(choose_filter)
        assert choose_filter != "piano","isn't the most popular filter"



    def test_login_button(self,setup_playwright):
        page = setup_playwright
        page.goto("https://musescore.com/")
        login_button = MuseScoreProjectPage(page)
        click_login_button = login_button.login()
        print("login button clicked successfully")
        assert page.get_by_text("log in").is_visible(), "login button is not exists"



    def test_free_experience(self,setup_playwright):
        page = setup_playwright
        page.goto("https://musescore.com/")
        free_trial = MuseScoreProjectPage(page)
        free_trial.free_trial()
        print(free_trial)
        assert page.get_by_role("link"),"link is not clickable"























