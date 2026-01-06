
def get_site(site):
    open_site = None
    if site.lower() == 'nopcomm':
        open_site = "https://demo.nopcommerce.com/"
    elif site.lower() == 'ninja':
        open_site = "https://tutorialsninja.com/demo/"
    elif site.lower() == 'saucedemo':
        open_site = "https://www.saucedemo.com/"
    else:
        print("Invalid site selection")
    return open_site