def before_all(context):
    from playwright.sync_api import sync_playwright
    context.playwright = sync_playwright().start()
    
def before_scenario(context, scenario):
    # Create a new browser instance for each scenario
    context.browser = context.playwright.chromium.launch(headless=False)  # Set headless=True to run without UI
    context.page = context.browser.new_page()
    
def after_scenario(context, scenario):
    # Close browser after each scenario
    if hasattr(context, 'browser'):
        context.browser.close()

def after_all(context):
    context.playwright.stop()
