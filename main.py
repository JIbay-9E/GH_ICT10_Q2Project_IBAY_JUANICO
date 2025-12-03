from pyscript import document, display


def calculate_grade(e):
        m = float(document.getElementById('math').value)
        s = float(document.getElementById('science').value)
        en = float(document.getElementById('english').value)
        ss = float(document.getElementById('social_studies').value)
        avg = (m + s + en + ss) / 4
        display(f'Average: {avg}', target='output')







Band = [
        'Band club',
        'Description: A club where students learn how to play instruments',
        'Meeting time: Fridays 2:30pm-4:00pm',
        'Location: 8th floor',
        'Advisor: Sir Almine',
        'Number of members: 50',
        ]

Basketball_varisty = [
        'Basketball varsity',
        'Description: Students play basketball',
        'Meeting time: Mondays 6:00pm-7:00pm',
        'Location: quadrangle',
        'Advisor: Sir Amargo',
        'Number of members: 30',
        ]

Social_Science_club = [
        'Social Science club',
        'Description: A club where students talk about social sciences',
        'Meeting time: Tuesdays 2:30pm-4:00pm',
        'Location: 7th floor',
        'Advisor: Maam Neena',
        'Number of members: 19',
        ]



def select_changed(e):
    document.getElementById('info').innerHTML = ''

    val = int(document.getElementById('select').value)
    club_list = [Band, Basketball_varisty, Social_Science_club]
    for sel in club_list[val-1:val]:
        for line in sel:
            display(line, target='info')