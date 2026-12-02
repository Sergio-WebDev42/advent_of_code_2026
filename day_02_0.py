robot_prog = "oroyoooyooroooryoyyrryryyoyoyovvrroooggogyygvooyyvgogoyvrogogooryvygyvoovogoygorogoggoovyyvgryryvovroooyvyoorvgyogryyyoyyvvogvgyoyyoogvgroyoyogyroogovyoogooyrvoggyrgyrgygyyrgogovggyovoooovrgvooogovoooyyvyovvyoroyygvrororrvoovovyryovoooyygoyvgggyyrvyoyvyoogovyyryrvgyyoovovoroooyovoyrovryyvoogooyggyvgryyvoyrgoyogvoovvgygryvyoyvoyoogygvryoogyoryyygoygvyvvoyyoyooryyovorvorooyoyoyooorvooogooryygygoooyvogovyovyooygrroyorvryvooyroyvgoyovyvygorrrvvgooygyyyyvvoogovyyyoyyrvvyyvyoyroorgyoyovyoovyvvogyyyyoyogvovrvgyryvooyvyyovgoroyvyooovoyvyyorvrroyryvyyoooovogyvvvoggyorovooyyovyrgyvyvyyvyyyoovoovrgooooovorvyyyooorroogggyyygoyoygyyvgyygyrovygyvorroovvooooooyyvyvoygryrogvoyvvoovgoyoyovvorooyovoyoyovyvyovrogogrooyvvgyvoyyyrgyrovrovgooyorygvoyooyoovygyroryvyovrooyvooyyrvrorvogyyoorgyvvyyyoryyrrygvrvovyvvroyoggvyrrovggggyyoogooggovyooyoroyyrvroyoovoyorogvyvyoryyroooogogyogyovogryygovroyvgoorryyvgygyoygoog"
path = "roygbv"
p = 0
distance = 0
for r in robot_prog:
    distance += 1
    p += 1
    if p >= len(path):
        p = 0
    while r != path[p]:
        distance += 1
        p += 1
        if p >= len(path):
            p = 0
print(distance)
