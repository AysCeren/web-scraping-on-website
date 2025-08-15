from bs4 import BeautifulSoup
import requests
import time

html_text = requests.get('https://m.timesjobs.com/mobile/jobs-search-result.html?txtKeywords=python&cboWorkExp1=-1&txtLocation=').text
soup = BeautifulSoup(html_text, 'lxml') #lxml is the parser type

unfamiliar_skill = input(">")
print("Filtering out ", unfamiliar_skill)

def find_jobs():
    jobs_list_ul = soup.find("ul", id="jobsListULid")
    jobs = jobs_list_ul.find_all("li")
    for index, job in enumerate(jobs):
        if job.find("span", class_ = "srp-comp-name"):
            company_name = job.find("span", class_ = "srp-comp-name").text.replace(' ','')
            key_skill_list = []
            if job.find("div", class_= "srp-keyskills"):
                key_skills = job.find("div", class_= "srp-keyskills").find_all("a")
                for skill in key_skills:
                    if skill != unfamiliar_skill:
                        key_skill_list.append(skill.text.replace(' ',''))
                with open(f'posts/{index+1}.txt', "w") as file:
                    file.write(f'''
                    Company Name: {company_name}
                    Required Skills: {key_skill_list}
                    ''')
              


#for a in jobs_list_ul.find("li").find("div", class_= "srp-keyskills").find_all("a")
    #print(a.text)

if __name__ == '__main__':
    while True:
        find_jobs()
        time_wait = 10
        print(f'Waiting {time_wait} seconds...')
        time.sleep(time_wait * 60)



'''
 company_names = []
    for job_list_li in jobs_list_ul.find_all("li"):
        company_name_span = job_list_li.find("span", class_ = "srp-comp-name")
        if company_name_span:
            company_names.append(company_name_span.text.replace(' ',''))'''