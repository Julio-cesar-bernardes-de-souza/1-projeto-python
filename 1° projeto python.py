from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    navegador = pw.chromium.launch()
    pagina = navegador.new_page()
    pagina.goto("https://www.google.com")
    pagina.goto("https://www.cnnbrasil.com.br/")


    pagina.screenshot(path="screenshot.jpeg")
    saved_screenshot = pagina.screenshot()
    print(type(saved_screenshot))
    save_as_file.close()
    navegador.close()