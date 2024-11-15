import requests
import os
import re

search_term = {
    "title11": "Grace Poe Memes: The Presidential Contender Who Always Delivers",
    "title12": "Memes of Grace Poe: A Fighter for Filipino Rights",
    "title13": "Cynthia Villar Memes: The Senate's Strongest Female Leader",
    "title14": "Memes of Cynthia Villar: Building Roads and Creating Change",
    "title15": "Kiko Pangilinan Memes: The Senator Who Fights for the Poor",
    "title16": "Memes of Kiko Pangilinan: Laughter with a Touch of Advocacy",
    "title17": "Ramon Bong Revilla Memes: The Action Star Who Entered Politics",
    "title18": "Memes of Bong Revilla: From Movie Hero to Political Figure",
    "title19": "Ronald 'Bato' dela Rosa Memes: The Tough Guy Who Always Gets the Job Done",
    "title20": "Memes of Bato dela Rosa: The Senator Who's Always in Action",
    "title21": "Miguel Zubiri Memes: The Senate's Hardworking Leader",
    "title22": "Memes of Miguel Zubiri: The Man Who Knows How to Win",
    "title23": "Risa Hontiveros Memes: The Champion for Women and Children",
    "title24": "Memes of Risa Hontiveros: The Senator Who Never Stops Fighting",
    "title25": "Bong Go Memes: The Man Who Takes Action for Every Filipino",
    "title26": "Lito Lapid Memes: The Senator Who's Always in the Spotlight",
    "title27": "Bongbong Marcos Memes: Political Dynasty and Filipino Memes",
    "title28": "Imee Marcos Memes: The Marcos Legacy Continues with Humor",
    "title29": "Nancy Binay Memes: Senate's Fresh Voice for the People",
    "title30": "Grace Poe Memes: The Fighter Who Never Surrenders",
    "title31": "Cynthia Villar Memes: Senate's Backbone of Advocacy",
    "title32": "Kiko Pangilinan Memes: Laughing with the Senator of the Masses",
    "title33": "Ramon Bong Revilla Memes: The Action Star Who’s Also a Politician",
    "title34": "Ronald Bato dela Rosa Memes: The Strongman Who Keeps Fighting for Change",
    "title35": "Miguel Zubiri Memes: The Senator Who Delivers Results",
    "title36": "Risa Hontiveros Memes: The Brave and Strong Woman of the Senate",
    "title37": "Bong Go Memes: The Senator Who's Always There for Filipinos",
    "title38": "Lito Lapid Memes: From Action Movies to Senate Sessions",
    "title39": "Bongbong Marcos Memes: The Comeback Kid of Philippine Politics",
    "title40": "Imee Marcos Memes: The Woman Behind the Marcos Family's Political Power",
    "title41": "Nancy Binay Memes: Political Humor from a Senate Newcomer",
    "title42": "Grace Poe Memes: The Presidential Hopeful Who Keeps Us Laughing",
    "title43": "Cynthia Villar Memes: The Senator Who's Building a Better Philippines",
    "title44": "Kiko Pangilinan Memes: Fighting for a Better Tomorrow",
    "title45": "Ramon Bong Revilla Memes: A Politician with a Heart of Gold",
    "title46": "Ronald Bato dela Rosa Memes: The Toughest Senator with a Soft Side",
    "title47": "Miguel Zubiri Memes: The Voice of the Common Filipino",
    "title48": "Risa Hontiveros Memes: The Advocate Who Turns Battles into Humor",
    "title49": "Bong Go Memes: The Senator Who Brings a Smile to the Filipino",
    "title50": "Lito Lapid Memes: The Action Star Who Continues to Serve",
    "title51": "Bongbong Marcos Memes: The Marcos Name Lives on in Laughter",
    "title52": "Imee Marcos Memes: A Marcos Who Stays True to Her Legacy",
    "title53": "Nancy Binay Memes: Keeping It Real in Philippine Politics",
    "title54": "Grace Poe Memes: The Strong Woman in Philippine Politics",
    "title55": "Cynthia Villar Memes: Advocacy with a Smile",
    "title56": "Kiko Pangilinan Memes: Senator for the People and Laughter",
    "title57": "Ramon Bong Revilla Memes: The Man Who Inspired Generations",
    "title58": "Ronald Bato dela Rosa Memes: A Strongman Who Brings Smiles",
    "title59": "Miguel Zubiri Memes: The One Who Always Fights for the Filipino",
    "title60": "Risa Hontiveros Memes: Senate's Advocate for Women's Rights",
    "title61": "Bong Go Memes: The People's Senator",
    "title62": "Lito Lapid Memes: Senate's Heartthrob and Action Star",
    "title63": "Bongbong Marcos Memes: His Name is Synonymous with Laughter",
    "title64": "Imee Marcos Memes: The Marcos Family Legacy Lives On",
    "title65": "Nancy Binay Memes: Brightening Up the Senate with a Smile",
    "title66": "Grace Poe Memes: The Lady with the Strength to Lead",
    "title67": "Cynthia Villar Memes: The Senate's Advocate for Agricultural Reform",
    "title68": "Kiko Pangilinan Memes: Championing Filipino Farmers with a Smile",
    "title69": "Ramon Bong Revilla Memes: The Iconic Senator Who Always Delivers",
    "title70": "Ronald Bato dela Rosa Memes: From Police to Politics with Humor",
    "title71": "Miguel Zubiri Memes: Building a Future for the Filipino People",
    "title72": "Risa Hontiveros Memes: Laughing While Fighting for the Marginalized",
    "title73": "Bong Go Memes: A Senate Champion for the Filipino People",
    "title74": "Lito Lapid Memes: The Man Who Has Lived a Lifetime of Action",
    "title75": "Bongbong Marcos Memes: A Politician Who Brings the Laughter",
    "title76": "Imee Marcos Memes: The Marcos Legacy Reimagined",
    "title77": "Nancy Binay Memes: The Senate's Smiling Advocate",
    "title78": "Grace Poe Memes: The Brave Leader Who Fights for Every Filipino",
    "title79": "Cynthia Villar Memes: Senate’s Strong Advocate for Agriculture",
    "title80": "Kiko Pangilinan Memes: The Advocate for Social Justice",
    "title81": "Ramon Bong Revilla Memes: His Legacy Continues to Inspire",
    "title82": "Ronald Bato dela Rosa Memes: The Strongman Who Brings Change",
    "title83": "Miguel Zubiri Memes: A Senator with a Passion for the Filipino People",
    "title84": "Risa Hontiveros Memes: Senate's Leading Advocate for Women's Empowerment",
    "title85": "Bong Go Memes: Always Serving the Filipino People",
    "title86": "Lito Lapid Memes: The Icon of Strength and Humor",
    "title87": "Bongbong Marcos Memes: Laughing Through the Legacy of the Marcos Family",
    "title88": "Imee Marcos Memes: Strong-Willed and Fearless",
    "title89": "Nancy Binay Memes: Breaking Barriers in Philippine Politics",
    "title90": "Grace Poe Memes: The Politician Who Stands Strong in the Face of Adversity",
    "title91": "Cynthia Villar Memes: The Senator Who Champions Filipino Farmers",
    "title92": "Kiko Pangilinan Memes: Making a Difference for the Filipino Farmers",
    "title93": "Ramon Bong Revilla Memes: The Politician with a Heart for the Masses",
    "title94": "Here's a continuation of meme title ideas for the politicians you listed",
    "title95": "Ronald Bato dela Rosa Memes: Strong, Fearless, and Always Making Waves",
    "title96": "Miguel Zubiri Memes: The Senator Who Never Gives Up",
    "title97": "Risa Hontiveros Memes: Strong, Inspirational, and Unstoppable",
    "title98": "Bong Go Memes: Serving the Nation with a Smile and a Mission",
    "title99": "Lito Lapid Memes: From Action Star to Political Icon",
    "title100": "Bongbong Marcos Memes: A Legacy Rewritten with Laughter",
    "title101": "Imee Marcos Memes: The Marcos Legacy, Now with Humor",
    "title102": "Nancy Binay Memes: The Senator with a Heart for the People",
    "title103": "Grace Poe Memes: Leading with Strength and Grace",
    "title104": "Cynthia Villar Memes: Advocating for Agriculture with Passion",
    "title105": "Kiko Pangilinan Memes: A Fighter for Social Justice",
    "title106": "Ramon Bong Revilla Memes: From Movie Hero to Political Leader",
    "title107": "Ronald Bato dela Rosa Memes: Policing the Senate with Humor",
    "title108": "Miguel Zubiri Memes: Champion of Filipino Interests",
    "title109": "Risa Hontiveros Memes: Laughter with Advocacy for the Marginalized",
    "title110": "Bong Go Memes: Senate's Advocate for the People",
    "title111": "Lito Lapid Memes: Icon of Action and Integrity",
    "title112": "Bongbong Marcos Memes: Carrying the Marcos Name with Humor",
    "title113": "Imee Marcos Memes: Political Survivor with a Sense of Humor",
    "title114": "Nancy Binay Memes: Always Smiling, Always Serving",
    "title115": "Grace Poe Memes: A Force for Change in the Senate",
    "title116": "Cynthia Villar Memes: Power, Passion, and Advocacy",
    "title117": "Kiko Pangilinan Memes: Leading the Fight for Filipino Farmers",
    "title118": "Ramon Bong Revilla Memes: From Hero to Public Servant",
    "title119": "Ronald Bato dela Rosa Memes: A Senator with Strength and Humor",
    "title120": "Miguel Zubiri Memes: Senate's Hardest Working Politician",
    "title121": "Risa Hontiveros Memes: Champion of Women's Rights",
    "title122": "Bong Go Memes: Making Every Filipino's Life Better",
    "title123": "Lito Lapid Memes: The Senator Who Stays True to His Roots",
    "title124": "Bongbong Marcos Memes: The Politician Who Knows How to Laugh",
    "title125": "Imee Marcos Memes: Marcos, With a Touch of Humor",
    "title126": "Nancy Binay Memes: Breaking New Grounds in Philippine Politics",
    "title127": "Grace Poe Memes: The Brave Leader Who Never Quits",
    "title128": "Cynthia Villar Memes: From Advocate to Influential Leader",
    "title129": "Kiko Pangilinan Memes: Always in the Fight for a Better Tomorrow",
    "title130": "Ramon Bong Revilla Memes: From Action to Politics, With Style",
    "title131": "Ronald Bato dela Rosa Memes: Keeping the Peace with Laughter",
    "title132": "Miguel Zubiri Memes: Advocate for Change, Advocate for You",
    "title133": "Risa Hontiveros Memes: Inspiring Change, One Meme at a Time",
    "title134": "Bong Go Memes: Senate’s Mr. Service",
    "title135": "Lito Lapid Memes: The Senator Who Wears His Heart on His Sleeve",
    "title136": "Bongbong Marcos Memes: The Marcos Family, Re-imagined with Humor",
    "title137": "Imee Marcos Memes: Strong, Independent, and Full of Laughs",
    "title138": "Nancy Binay Memes: The Politician Who Listens to the People",
    "title139": "Grace Poe Memes: The Senator Who Stands Tall",
    "title140": "Cynthia Villar Memes: The Senate’s Pillar of Strength",
    "title141": "Kiko Pangilinan Memes: Advocate, Fighter, and Meme Star",
    "title142": "Ramon Bong Revilla Memes: From Star to Senator with a Smile",
    "title143": "Ronald Bato dela Rosa Memes: The Senator Who’s Always on Duty",
    "title144": "Miguel Zubiri Memes: The Fighter Who Always Wins",
    "title145": "Risa Hontiveros Memes: Empowering the Filipino Women with Humor",
    "title146": "Bong Go Memes: Your Senator, Your Hero",
    "title147": "Lito Lapid Memes: Heroic Laughs, Heroic Leadership",
    "title148": "Bongbong Marcos Memes: Laughing Through a Legacy",
    "title149": "Imee Marcos Memes: Legacy, Laughter, and Love",
    "title150": "Nancy Binay Memes: Senate's Heart and Soul",
    "title151": "Grace Poe Memes: The Unstoppable Leader with a Sense of Humor",
    "title152": "Cynthia Villar Memes: Leading the Charge for Filipino Farmers",
    "title153": "Kiko Pangilinan Memes: Senator for Social Justice and Laughter",
    "title154": "Ramon Bong Revilla Memes: The Man Who Entered Politics to Serve",
    "title155": "Ronald Bato dela Rosa Memes: The Senator Who’s Always on Guard",
    "title156": "Miguel Zubiri Memes: The Senator Who Delivers Results",
    "title157": "Risa Hontiveros Memes: A Champion for Women's Rights with Humor",
    "title158": "Bong Go Memes: The Man Who Is Always Ready to Help",
    "title159": "Lito Lapid Memes: Action, Politics, and Laughter Combined",
    "title160": "Bongbong Marcos Memes: The Marcos Name Re-imagined with Laughter",
    "title161": "Imee Marcos Memes: Marcos, The Fun and Fearless Senator",
    "title162": "Nancy Binay Memes: The Smiling Senator Who Works for the People",
    "title163": "Grace Poe Memes: Leading with Grace, Strength, and Humor",
    "title164": "Cynthia Villar Memes: Advocating for the Future of Filipino Farmers",
    "title165": "Kiko Pangilinan Memes: Fighting for Farmers, Fighting for Change",
    "title166": "Ramon Bong Revilla Memes: The Action Star Who Transitioned to Senate Leadership",
    "title167": "Ronald Bato dela Rosa Memes: The Senator Who Defends With a Smile",
    "title168": "Miguel Zubiri Memes: The Workhorse of the Philippine Senate",
    "title169": "Risa Hontiveros Memes: Standing Up for Women with Humor",
    "title170": "Bong Go Memes: Action and Service in Every Meme",
    "title171": "Lito Lapid Memes: The Senator Who Never Shies Away from Action",
    "title172": "Bongbong Marcos Memes: A Legacy Revived Through Laughter",
    "title173": "Imee Marcos Memes: The Marcos Legacy Re-imagined",
    "title174": "Nancy Binay Memes: Senate’s Smiling Powerhouse",
    "title175": "Grace Poe Memes: Empowering Filipinos Through Leadership and Laughter",
    "title176": "Cynthia Villar Memes: The Advocate for Rural Development with Wit",
    "title177": "Kiko Pangilinan Memes: Champion of Social Change and Laughter",
    "title178": "Ramon Bong Revilla Memes: From Movies to the Senate with Humor",
    "title179": "Ronald Bato dela Rosa Memes: Protecting the People with Humor",
    "title180": "Miguel Zubiri Memes: Champion of Filipino Interests",
    "title181": "Risa Hontiveros Memes: The Politician Who Keeps Fighting",
    "title182": "Bong Go Memes: Always Ready to Serve the Filipino People",
    "title183": "Lito Lapid Memes: The Senator Who’s Always Ready to Act",
    "title184": "Bongbong Marcos Memes: The Marcos Name, Re-imagined for Today",
    "title185": "Imee Marcos Memes: The Marcos Legacy with a Fun Twist",
    "title186": "Nancy Binay Memes: The Smiling Politician Who’s All Heart",
    "title187": "Grace Poe Memes: Leading the Charge with Strength and Laughter",
    "title188": "Cynthia Villar Memes: Fighting for Filipino Farmers with a Smile",
    "title189": "Kiko Pangilinan Memes: Championing the Filipino People",
    "title190": "Ramon Bong Revilla Memes: From the Silver"
}

for key, search_query in search_term.items():
    url = "https://www.googleapis.com/customsearch/v1"
    params = {
        "key": "AIzaSyAByTLIcIlVJQ2EYbS71bRAaYsP13F-yMY",
        "cx": "1239e082c7e4d429f",
        "q": search_query,
        "searchType": "image",
    }

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        results = response.json()
    except requests.exceptions.RequestException as e:
        print(f"API request failed: {e}")
        exit(1)

    save_folder = r"D:\Ronnie\Commission\Pat-pat\project\downloaded_images"
    os.makedirs(save_folder, exist_ok=True)

    def sanitize_filename(filename):
        return re.sub(r'[<>:"/\\|?*]', '_', filename)

    if 'items' in results:
        for index, item in enumerate(results['items']):
            image_url = item['link']
            print(f"Downloading image {index + 1}: {image_url}")

            try:
                img_response = requests.get(image_url, stream=True)
                img_response.raise_for_status()

                ext = os.path.splitext(image_url)[-1].lower()
                valid_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.webp', '.bmp', '.tiff']
                if ext not in valid_extensions:
                    ext = '.jpg' 

                filename = image_url.replace("https://", "").replace("/", "_")
                filename = sanitize_filename(filename)

                if len(filename) > 100:
                    filename = filename[:100]

                file_path = os.path.join(save_folder, f"{filename}{ext}")

                with open(file_path, 'wb') as img_file:
                    for chunk in img_response.iter_content(1024):
                        img_file.write(chunk)

                print(f"Saved to: {file_path}")
            except requests.exceptions.RequestException as e:
                print(f"Failed to download {image_url}: {e}")
    else:
        print("No image results found.")
