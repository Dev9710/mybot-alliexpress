from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=100)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://login.aliexpress.com/")

    print("👉 Connecte-toi manuellement à ton compte AliExpress.")
    print("   Quand tu es connecté et sur la page d'accueil > appuie sur Entrée ici.")

    input("Appuie sur Entrée quand connecté...")

    context.storage_state(path="session.json")
    print("✅ session.json sauvegardé.")

    browser.close()
