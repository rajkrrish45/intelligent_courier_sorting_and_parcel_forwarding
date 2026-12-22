graph = {}
parcels = []
centreQueues = {}

centreCapacity = {}
currentLoad = {}

unavailableCentres = []
unavailableLinks = []

maxParcels = 0
routeWeightLimits = {}

maxCartsPerCentre = 1
maxLinksPerCentre = 0


def get_text(message):
    while True:
        value = input(message).strip()

        if value:
            return value

        print('This field cannot be empty. Please re-enter it.')

def get_int(message, minimum=None):
    while True:
        value = input(message).strip()
        if value.isdigit():
            number = int(value)
            if minimum is not None and number < minimum:
                print('Please enter a value of at least', minimum)
            else:
                return number
        else:
            print('Invalid number. Please re-enter this field.')

def get_float(message, minimum=None):
    while True:
        value = input(message).strip()
        if value.replace('.', '', 1).isdigit() and value.count('.') <= 1:
            number = float(value)
            if minimum is not None and number < minimum:
                print('Please enter a value of at least', minimum)
            else:
                return number
        else:
            print('Invalid number. Please re-enter this field.')


def linkkey(a, b):
    return '-'.join(sorted([a, b]))


def addcentre():
    global maxLinksPerCentre
    n = get_int('Enter number of distribution centres to add: ', 1)
    new_centres = []

    for i in range(n):
        centre = get_text('\nEnter centre name: ').upper()
        while centre in graph:
            print('Centre already exists!')
            centre = get_text('Enter another centre name: ').upper()
        graph[centre] = []
        new_centres.append(centre)
    createqueues()
    if len(graph) == 1:
        print('Only one distribution centre is available.')
        return
    for centre in new_centres:
        while True:
            c = get_int(f'\nEnter total number of connections for {centre}: ', 0)
            if c > len(graph) - 1:
                print('A centre cannot connect to more than',len(graph) - 1,'other centres.')
            elif maxLinksPerCentre > 0 and c > maxLinksPerCentre:
                print('The administrator limit is',maxLinksPerCentre,'links.')
            elif c < len(graph[centre]):
                print('This centre already has',len(graph[centre]),'connections. Enter a higher value.')
            else:
                break
        added = len(graph[centre])
        while added < c:
            connect = get_text(f'Enter connected centre of {centre}: ').upper()
            if connect not in graph:
                print('Invalid centre! Please enter an existing centre.')
            elif connect == centre:
                print('A centre cannot connect to itself!')
            elif connect in graph[centre]:
                print('These centres are already connected!')
            elif (maxLinksPerCentre > 0 and len(graph[connect]) >= maxLinksPerCentre):
                print(connect,'has already reached its maximum link limit.')
            else:
                graph[centre].append(connect)
                graph[connect].append(centre)
                # SET WEIGHT LIMIT FOR THIS CONNECTION
                pair = linkkey(centre, connect)
                routeWeightLimits[pair] = get_float(f'Enter maximum weight per cycle for 'f'{centre} to {connect}: ',0.01)
                added += 1
    print('\nDistribution centres added successfully!')


def createqueues():
    for centre in graph:
        if centre not in centreQueues:
            centreQueues[centre] = {'EXPRESS': [],'NORMAL': []}
            centreCapacity[centre] = 5
            currentLoad[centre] = 0


def dspcentre():
    if len(graph) == 0:
        print('No distribution centres available!')
        return
    print('\nDISTRIBUTION NETWORK')
    for centre in graph:
        print('\nCENTRE         :', centre)
        print('Connected to     :', graph[centre])
        print('Current load     :', currentLoad[centre])
        print('Maximum capacity :', centreCapacity[centre])
        print('STATUS:','UNAVAILABLE' if centre in unavailableCentres else 'AVAILABLE')
        for neighbour in graph[centre]:
            pair = linkkey(centre, neighbour)
            status = ('UNAVAILABLE'if pair in unavailableLinks else 'AVAILABLE')
            print(f'  Link {centre} - {neighbour}:',status,'| Maximum weight:',routeWeightLimits.get(pair, 0),'kg')



def administrator():
    global maxCartsPerCentre, maxLinksPerCentre
    while True:
        print('\n--------- ADMINISTRATOR MENU ---------')
        print('1. Set maximum carts per centre at a time')
        print('2. Set maximum links per centre')
        print('3. Return to main menu')
        choice = get_int('Enter your choice: ', 1)
        if choice == 1:
            maxCartsPerCentre = get_int('Enter maximum number of carts per centre: ', 1)
            print('Maximum carts per centre set to',maxCartsPerCentre)
        elif choice == 2:
            value = get_int('Enter maximum links per centre: ', 1)
            if any(len(graph[c]) > value for c in graph):
                print('This limit is lower than the current connections of a centre.')
                print('Choose a value that is at least the current maximum.')
            else:
                maxLinksPerCentre = value
                print('Maximum links per centre set to',maxLinksPerCentre)
        elif choice == 3:
            return
        else:
            print('Invalid choice!')


def configurecart():
    global maxParcels
    count = get_int('Enter maximum parcels per cart trip: ', 1)
    maxParcels = count
    print('Maximum parcels per cart set to', maxParcels)


def checkcapacity():
    for centre in graph:
        if currentLoad[centre] >= centreCapacity[centre]:
            if centre not in unavailableCentres:
                unavailableCentres.append(centre)
                print(centre,'is temporarily unavailable (capacity reached)!')
        elif centre in unavailableCentres:
            unavailableCentres.remove(centre)
            print(centre, 'is available again!')


def addparcel():
    if len(graph) == 0:
        print('Please establish distribution centres first!')
        return
    if maxParcels <= 0:
        print('Please configure maximum parcels per cart first ! ''Select option 11')
        return
    p = {}
    p['id'] = get_text('Enter parcel ID: ').upper()
    if any(parcel['id'] == p['id'] for parcel in parcels):
        print('Parcel ID already exists! Enter different parcel ID')
        return
    p['source'] = get_text('Enter source: ').upper()
    if p['source'] not in graph:
        print('Invalid source centre!')
        return
    p['destination'] = get_text('Enter destination: ').upper()
    if p['destination'] not in graph:
        print('Invalid destination centre!')
        return
    if p['source'] == p['destination']:
        print('Source and destination cannot be the same!')
        return
    if p['source'] in unavailableCentres:
        print('Source centre is currently unavailable!')
        return
    p['weight'] = get_float('Enter weight: ', 0.01)
    while True:
        p['category'] = get_text('Enter category (EXPRESS/NORMAL): ').upper()
        if p['category'] in ['EXPRESS', 'NORMAL']:
            break
        print('Invalid category!')
    if currentLoad[p['source']] >= centreCapacity[p['source']]:
        print('Source centre has reached its capacity!')
        return
    
    p['currentCentre'] = p['source']
    p['status'] = 'UNDELIVERED'
    p['route'] = bfs(p['source'],p['destination'])
    p['rerouteHistory'] = []
    p['affected'] = False
    parcels.append(p)
    centreQueues[p['source']][p['category']].append(p)
    currentLoad[p['source']] += 1
    checkcapacity()
    print('\nParcel successfully added!')
    print('Assigned to:', p['source'])
    if len(p['route']) == 0:
        print('WARNING: No valid route currently available!')
        print('Parcel will remain at the source centre.')
    else:
        print('Assigned route:', ' -> '.join(p['route']))


def bfs(source, destination):
    if source not in graph or destination not in graph:
        return []
    queue = [source]
    parent = {source: None}
    while len(queue) > 0:
        current = queue.pop(0)
        if current == destination:
            break
        for neighbour in graph[current]:
            pair = linkkey(current, neighbour)
            
            if pair in unavailableLinks:
                continue
            

            if (neighbour in unavailableCentres and neighbour != destination):
                continue
            if neighbour not in parent:
                queue.append(neighbour)
                parent[neighbour] = current
    if destination not in parent:
        return []
    route = []
    current = destination
    while current is not None:
        route.append(current)
        current = parent[current]
    route.reverse()
    return route


def updateroutes(reason='Route changed due to network restrictions'):
    for p in parcels:
        if p['status'] == 'DELIVERED':
            continue
        old_route = p['route'][:]
        new_route = bfs(p['currentCentre'],p['destination'])
        if old_route != new_route:
            p['rerouteHistory'].append({'old': old_route,'new': new_route,'reason': reason})
            p['affected'] = True
        p['route'] = new_route


def dsproute():
    if len(parcels) == 0:
        print('No parcels available!')
        return
    pid = get_text('Enter parcel ID: ').upper()
    updateroutes()
    for p in parcels:
        if p['id'] == pid:
            if p['status'] == 'DELIVERED':
                print('Parcel has already been delivered to',p['destination'])
                return
            route = p['route']
            if len(route) == 0:
                print('No valid route currently available!')
                return
            print('\nCURRENT ROUTE:')
            print(' -> '.join(route))
            print('Number of connections:', len(route) - 1)
            return
    print('Parcel not found!')


def dspparcel():
    if len(graph) == 0:
        print('No distribution centres available!')
        return
    centre = get_text('Enter centre name: ').upper()
    if centre not in graph:
        print('Centre does not exist!')
        return
    updateroutes()
    found = False
    for p in parcels:
        if (p['currentCentre'] == centre and p['status'] == 'UNDELIVERED'):
            print('\nPARCEL ID :', p['id'])
            print('SOURCE      :', p['source'])
            print('DESTINATION :', p['destination'])
            print('WEIGHT      :', p['weight'])
            print('CATEGORY    :', p['category'])
            print('STATUS      :', p['status'])
            print('REROUTED    :','YES' if p['affected'] else 'NO')
            found = True
    if not found:
        print('No parcels currently available at this centre!')


def dspqueue():
    if len(centreQueues) == 0:
        print('No centre queues available!')
        return
    centre = get_text('Enter centre name: ').upper()
    if centre not in centreQueues:
        print('Centre does not exist!')
        return
    for category in ['EXPRESS', 'NORMAL']:
        print('\n', category, 'QUEUE OF', centre)
        if len(centreQueues[centre][category]) == 0:
            print('Queue is empty!')
        else:
            c = 0
            for p in centreQueues[centre][category]:
                c += 1
                print('\nPARCEL', c)
                print('ID          :', p['id'])
                print('DESTINATION :', p['destination'])
                print('WEIGHT      :', p['weight'])


def dspdelivered():
    if len(graph) == 0:
        print('No distribution centres available!')
        return
    centre = get_text('Enter destination centre: ').upper()
    if centre not in graph:
        print('Invalid centre!')
        return
    found = False
    for p in parcels:
        if (p['status'] == 'DELIVERED'and p['destination'] == centre):
            print('\nPARCEL ID :', p['id'])
            print('SOURCE      :', p['source'])
            print('WEIGHT      :', p['weight'])
            found = True
    if not found:
        print('No delivered parcels found!')


def dspunkt():
    if len(graph) == 0:
        print('No distribution centres available!')
        return
    centre = get_text('Enter centre name: ').upper()
    if centre not in graph:
        print('Invalid centre!')
        return
    found = False
    for p in parcels:
        if (p['currentCentre'] == centre and p['status'] == 'UNDELIVERED'):
            print('\nPARCEL ID :', p['id'])
            print('DESTINATION :', p['destination'])
            print('CATEGORY    :', p['category'])
            print('WEIGHT      :', p['weight'])
            found = True
    if not found:
        print('No undelivered parcels found!')


def dspaffected():
    if len(graph) == 0:
        print('No distribution centres available!')
        return
    updateroutes()
    search = get_text('Enter centre name or link (example A or A-B): ').upper().replace(' ', '')
    found = False
    for p in parcels:
        if not p['affected']:
            continue
        for item in p['rerouteHistory']:
            old = item['old']
            new = item['new']
            match = False
            if '-' in search:
                parts = search.split('-')
                if len(parts) == 2:
                    a, b = parts
                    for route in [old, new]:
                        for i in range(len(route) - 1):
                            if (route[i] == a and route[i + 1] == b) or (route[i] == b and route[i + 1] == a):
                                match = True
            else:
                if search in old or search in new:
                    match = True
            if match:
                print('\nPARCEL ID     :', p['id'])
                print('CURRENT CENTRE :', p['currentCentre'])
                print('DESTINATION    :', p['destination'])
                print('PREVIOUS ROUTE :',' -> '.join(old) if old else 'No route available')
                print('NEW ROUTE      :',' -> '.join(new) if new else 'No route available')
                found = True
                break
    if not found:
        print('No affected parcels found!')


def dspreroute():
    updateroutes()
    found = False
    for p in parcels:
        if len(p['rerouteHistory']) > 0:
            found = True
            print('\nPARCEL ID       :', p['id'])
            print('CURRENT CENTRE  :', p['currentCentre'])
            print('DESTINATION     :', p['destination'])
            print('STATUS          :', p['status'])
            for item in p['rerouteHistory']:
                print('PREVIOUS ROUTE  :',' -> '.join(item['old'])if item['old']else 'No route available')
                print('NEW ROUTE       :',' -> '.join(item['new'])if item['new']else 'No route available')
                print('REASON          :', item['reason'])
    if not found:
        print('No parcels have been rerouted!')


def managelinks():
    if len(graph) == 0:
        print('No distribution centres available!')
        return
    while True:
        print('\n--------- TRANSPORTATION LINK MENU ---------')
        print('1. Make a transportation link unavailable')
        print('2. Restore a transportation link')
        print('3. Return to main menu')
        choice = get_int('Enter your choice: ', 1)
        if choice == 3:
            return
        if choice not in [1, 2]:
            print('Invalid choice!')
            continue
        a = get_text('Enter first centre: ').upper()
        b = get_text('Enter second centre: ').upper()
        if a not in graph or b not in graph:
            print('Invalid distribution centre!')
            continue
        if b not in graph[a]:
            print('These centres are not connected!')
            continue
        pair = linkkey(a, b)
        if choice == 1:
            if pair in unavailableLinks:
                print('This transportation link is already unavailable!')
            else:
                unavailableLinks.append(pair)
                print('Transportation link',a, '-', b,'is now unavailable!')
                updateroutes(f'Transportation link {a}-{b} became unavailable')
        elif choice == 2:
            if pair not in unavailableLinks:
                print('This transportation link is already available!')
            else:
                unavailableLinks.remove(pair)
                print('Transportation link',a, '-', b,'is available again!')
                updateroutes(f'Transportation link {a}-{b} became available again'                )


def transportparcel():
    if maxParcels <= 0:
        print('Please configure maximum parcels per cart first!')
        return
    if len(parcels) == 0:
        print('No parcels available for transport!')
        return

    updateroutes()
    moved = 0
    carts_used = {centre: 0 for centre in graph}
    link_weights_used = {}
    moved_ids = []
    cart_number = 0

    
    initial_queues = {}
    for centre in graph:
        initial_queues[centre] = {
            'EXPRESS': centreQueues[centre]['EXPRESS'][:],
            'NORMAL': centreQueues[centre]['NORMAL'][:]
        }


    for centre in graph:
        while carts_used[centre] < maxCartsPerCentre:
            next_centre = None


            for category in ['EXPRESS', 'NORMAL']:
                p = None
                for item in initial_queues[centre][category]:
                    if item['id'] not in moved_ids:
                        p = item
                        break

                if p is None:
                    continue

                route = bfs(centre, p['destination'])
                if len(route) < 2:
                    continue

                possible_next = route[1]
                if (possible_next != p['destination'] and
                    currentLoad[possible_next] >= centreCapacity[possible_next]):
                    continue

                pair = linkkey(centre, possible_next)
                limit = routeWeightLimits.get(pair, 0)
                used = link_weights_used.get(pair, 0)

                if p['weight'] <= limit - used:
                    next_centre = possible_next
                    break

            if next_centre is None:
                break


            selected = []
            free_slots = centreCapacity[next_centre] - currentLoad[next_centre]
            pair = linkkey(centre, next_centre)
            limit = routeWeightLimits.get(pair, 0)
            used = link_weights_used.get(pair, 0)
            total_weight = 0

            for category in ['EXPRESS', 'NORMAL']:
                for p in initial_queues[centre][category]:
                    if p['id'] in moved_ids:
                        continue

                    route = bfs(centre, p['destination'])
                    if len(route) < 2 or route[1] != next_centre:
                        break
                    if len(selected) >= maxParcels:
                        break
                    if next_centre != p['destination'] and free_slots <= 0:
                        break
                    if total_weight + p['weight'] + used > limit:
                        break

                    selected.append(p)
                    total_weight += p['weight']
                    if next_centre != p['destination']:
                        free_slots -= 1

                if len(selected) >= maxParcels:
                    break

            if len(selected) == 0:
                break


            carts_used[centre] += 1
            cart_number += 1
            print('\n--------------------------------')
            print('CART NUMBER:', cart_number)
            print('SOURCE CENTRE:', centre)
            print('NEXT CENTRE:', next_centre)
            print('PARCELS IN CART:', len(selected))
            print('TOTAL WEIGHT:', total_weight, 'kg')
            print('--------------------------------')

            link_weights_used[pair] = used + total_weight


            for p in selected:
                centreQueues[centre][p['category']].remove(p)
                currentLoad[centre] -= 1
                p['currentCentre'] = next_centre
                moved_ids.append(p['id'])

                if next_centre == p['destination']:
                    p['status'] = 'DELIVERED'
                    p['route'] = [next_centre]
                    print('Parcel', p['id'], 'delivered to', next_centre)
                else:
                    centreQueues[next_centre][p['category']].append(p)
                    currentLoad[next_centre] += 1
                    p['route'] = bfs(next_centre, p['destination'])
                    print('Parcel', p['id'], 'transported:', centre, '->', next_centre)

                moved += 1

            checkcapacity()

    updateroutes('Route changed due to centre capacity restrictions')


    print('\n--------- PROCESSING SUMMARY ---------')
    for centre in graph:
        print(centre, ':', carts_used[centre], 'cart(s) used')

    if moved == 0:
        print('\nNo parcels could be transported in this cycle.')
    else:
        print('\nTransport cycle completed.')
        print('Total carts used:', cart_number)
        print('Parcels moved:', moved)

    print('\nLINK WEIGHT UTILISATION')
    for pair in link_weights_used:
        print(pair.replace('-', ' - '), ':', link_weights_used[pair], '/', routeWeightLimits[pair], 'kg')

    print('\n--------- CURRENT PARCEL LOCATIONS ---------')
    for p in parcels:
        print('Parcel', p['id'], ':', p['currentCentre'], '| STATUS:', p['status'])


while True:
    print('\n\n--------------- MAIN MENU ---------------\n')
    print('1. Add distribution centres')
    print('2. Add a parcel')
    print('3. Display distribution network')
    print('4. Display parcel route')
    print('5. Display centre queues')
    print('6. Display delivered parcels')
    print('7. Display undelivered parcels')
    print('8. Display affected parcels')
    print('9. Display rerouting information')
    print('10. Transport parcels')
    print('11. Additional options')
    print('12. Exit')

    choice = get_int('\nEnter your choice: ', 1)

    match choice:
        case 1: addcentre()
        case 2: addparcel()
        case 3: dspcentre()
        case 4: dsproute()
        case 5: dspqueue()
        case 6: dspdelivered()
        case 7: dspunkt()
        case 8: dspaffected()
        case 9: dspreroute()
        case 10: transportparcel()
        case 11:
            while True:
                print('\n--------- ADDITIONAL OPTIONS ---------')
                print('1. Display parcel information')
                print('2. Configure cart capacity')
                print('3. Administrator option')
                print('4. Manage transportation links')
                print('5. Return to main menu')

                subchoice = get_int('\nEnter your choice: ', 1)

                match subchoice:
                    case 1:
                        dspparcel()
                    case 2:
                        configurecart()
                    case 3:
                        administrator()
                    case 4:
                        managelinks()
                    case 5:
                        break
                    case _:
                        print('Invalid choice!')

        case 12:
            print('Exited successfully!')
            break
        case _:
            print('Invalid choice!')
