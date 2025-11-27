from pyscript import display, element
#linking the id of html to py enhanced and/or improved by ChatGPT or Copilot
Math_club = {
    'Name' : 'Math Club',
    'Description' : 'We are a club that gives students the chance to show and further enhance their skills in Math through local and international competitions',
    'Meeting Time' : 'Every Monday from 2:30PM to 4:30PM',
    'Location' : 'Room 250, Fr. Roque Ruano Building',
    'Club Moderator' : 'Mr. Robin Ferma',
    'Number of Members' : 25,
    'Category' : 'Academic'
    }

Vball_varsity = {
    'Name' : 'Volleyball Varsity Team',
    'Description' : 'We, the Golden Spikers, fight and represent the school by playing our heart out for everyone. #GoUSTE #LabanparasaUSTE',
    'Training Time' : 'Every Thursday and Friday from 4:00PM to 7:00PM', 
    'Location' : 'UST Quadricentral Pavilion',
    'Team Coach' : 'Coach Kung Fu Reyes',
    'Number of Players' : 18,
    'Category' : 'Varsity Team'
        }

Com_arts = {
    'Name' : 'Communication Arts Club',
    'Description' : 'The Communication Arts Club is a group that enhances and showcases the creativity of students in writing and performing arts.',
    'Meeting Time' : 'Every Monday from 2:00PM to 5:00PM',
    'Location' : 'Room 130, St. Raymund De Peñafort Building',
    'Club Moderator' : 'Mr. Roman Loreto',
    'Number of Members' : 41,
    'Category' : 'Academic'
}


Soc_sci = {
    'Name' : 'Social Science Club',
    'Description' : 'We enlighten students through our vocal discussions about the different branches of Social Science and the social issues faced by our country today.',
    'Meeting Time' : 'Every Friday from 2:15PM to 4:30PM',
    'Location' : 'Room 130, St. Raymund De Peñafort Building',
    'Club Moderator' : 'Ms. Neena Libramonte',
    'Number of Members' : 19,
    'Category' : 'Academic'
}

Dead_poets = {
    'Name' : 'Dead Poets Society',
    'Description' : 'Inspired by the movie with the same name, The Dead Poets Society makes students feel alive through the beauty of poetry and literature.',
    'Meeting Time' : 'Every Wednesday from 3:00PM to 5:00PM',
    'Location' : 'Room 2304, St. Giorgio Frassati Building',
    'Club Moderator' : 'Mr. John Keating',
    'Number of Members' : 17,
    'Category' : 'Special'
}

Dance_club = {
    'Name' : 'Dance Club',
    'Description' : 'The Dance Club showcases the talents of our students through various dance performances. We also aim to let the students partake in these activities to express themselves and relieve their worries through dance.',
    'Meeting Time' : 'Every Tuesday from 3:00PM to 7:00PM',
    'Location' : 'Room 129, St. Martin De Porres Building',
    'Club Moderator' : 'Mr. Akihiro Martutani',
    'Number of Members' : 45,
    'Category' : 'Special'
}

Clubs = {
    'Math Club' : Math_club,
    'Volleyball Varsity Team' : Vball_varsity,
    'Communication Arts Club' : Com_arts,
    'Social Science Club' : Soc_sci,
    'Dead Poets Society' : Dead_poets,
    'Dance Club' : Dance_club
}

def show_info():
    selected_id = element("menu").value

    if selected_id == "":
        display("Please select a club", target='output')
        return
    
    club = club[selected_id]

    info = ""
    for key, value in club.items():
        info += f"{key}: {value}\n"
        

    display(info, target='output')
