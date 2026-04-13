import base64
import os
from datetime import datetime

import pytest
import pytest_html
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(options=options)

    yield driver

    driver.quit()


@pytest.fixture
def api_session():
    session = requests.Session()
    yield session
    session.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    extras = getattr(report, "extras", [])

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")

        if driver:
            screenshots_dir = "screenshots"
            os.makedirs(screenshots_dir, exist_ok=True)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            file_name = f"{item.name}_{timestamp}.png"
            file_path = os.path.join(screenshots_dir, file_name)

            driver.save_screenshot(file_path)

            with open(file_path, "rb") as image_file:
                encoded_image = base64.b64encode(image_file.read()).decode("utf-8")

            html = f"""
            <div style="padding:10px; border:1px solid #ddd; margin-top:10px;">
                <p><strong>Test name:</strong> {item.name}</p>
                <p><strong>Current URL:</strong> {driver.current_url}</p>
                <p><strong>Screenshot file:</strong> {file_path}</p>
                <p><strong>Screenshot:</strong></p>
                <img src="data:image/png;base64,{encoded_image}"
                     style="max-width:700px; border:1px solid #ccc;" />
            </div>
            """

            extras.append(pytest_html.extras.html(html))

        report.extras = extras