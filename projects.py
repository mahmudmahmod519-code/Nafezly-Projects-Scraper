from bs4 import BeautifulSoup
import requests
import cv2
import pandas as pd

base_url="https://nafezly.com/projects"

elements=[]

def get_projects():
  page_content=requests.get(base_url)
  soup=BeautifulSoup(page_content.content)

  parent_card=soup.find_all("div",attrs={"class":"project-box"})
  if(not parent_card):
    return
  for card in parent_card:
    have_divs=card.find("div",attrs={"class":"col-12 p-0 row d-flex"})
    #up div
    Links=have_divs.find("div",attrs={"class":"col-12 col-lg-9 p-0"})

    title=Links.find("div",attrs={"class":"d-block text-truncate overflow-hidden m-0"}).find("a").get_text(strip=True)
    link=Links.find("div",attrs={"class":"d-block text-truncate overflow-hidden m-0"}).find("a").attrs.get("href")
    link_informaion=Links.find("div",attrs={"class":"col-12 py-2 px-0"}).find("h3").get_text(strip=True)
    # print(title,link,link_informaion)
    
    
    #down div
    information=have_divs.find("div",attrs={"class":"col-12 col-lg-3 p-0"})
    each_div=information.find_all("div")
    info=[]
    for span in each_div:
      info.append(span.find("span").get_text(strip=True))

    elements.append({
        "title":title,
        "link":link,
        "link informaion":link_informaion,
        "discription":info
        })
      
#card -> div ->2div one for link and title two for information -> for each div->have span-> data


def page(number_of_page:int):
  url=f"{base_url}"

  if(number_of_page):
    return f"{url}?page={number_of_page}"
  else:
    return url


all_pages=bool(input("enter are you need all projects [y,N]: "))


if(not all_pages):

  number_page=int(input("enter number of page"))

  if(number_page!=0 or number_page!=None):
    base_url=page(number_page)
    get_projects()
else:
  for number_page in range(0,1000):
    base_url=page(number_page)
    get_projects()


pd.DataFrame(elements).to_csv("projects.csv")
pd.DataFrame(elements).to_html("projects.html")
