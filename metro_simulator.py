def load_data(file):
    graph = {}
    sttn_to_line = {}
    current = None

    file = open(file, "r")
    for line in file:
        line = line.strip()

        if line == "":
            continue
        if line == "BLUE_LINE":
            current = "Blue Line"
            continue
        if line == "BLUE_LINE_BRANCH_1":
            current = "Blue Line Vaishali Branch"
            continue
        if line == "BLUE_LINE_BRANCH_2":
            current = "Blue Line Noida Branch"
            continue
        if line == "MAGENTA_LINE":
            current = "Magenta Line"
            continue
        if line == "RED_LINE":
            current = "Red Line"
            continue
        if line == "VIOLET_LINE":
            current = "Violet Line"
            continue

        part = line.split(",")
        if len(part) < 3:
            continue

        sttn_from = part[0].strip()
        sttn_to = part[1].strip()
        time1 = int(part[2].strip())
        if sttn_from not in graph:
            graph[sttn_from] = {}

        graph[sttn_from][sttn_to] = time1
        if sttn_to not in graph:
            graph[sttn_to] = {}
        
        graph[sttn_to][sttn_from] = time1
        if sttn_from not in sttn_to_line:
            sttn_to_line[sttn_from] = current
        if sttn_to not in sttn_to_line:
            sttn_to_line[sttn_to] = current

    file.close()
    return (graph , sttn_to_line)


def hr_to_min(time2):
    h, m = map(int, time2.split(':'))
    return ((h * 60) + m)

def min_to_hr(min):
    min = min % (24 * 60)
    h = min // 60
    m = min % 60
    return (f"{h:02d}:{m:02d}")

def freq(hr):
    if (8<= hr <10) or (17<= hr< 19):
        return 4
    return 8


def next_metro_t_(sttn,current_t, graph , sttn_to_line):
    
    if sttn not in sttn_to_line:
        return "Station not found"
    
    current_min = hr_to_min(current_t)
    start_t_min = hr_to_min("06:00")
    end_t_min = hr_to_min("23:00")
    
    if current_min < start_t_min or current_min > end_t_min:
        return "No service available"
    
    total_t_min = current_min - start_t_min
    current_hr = current_min // 60
    freq1 = freq(current_hr)
    next_metro_min = ((total_t_min // freq1) + 1) * freq1
    next_metro_t = start_t_min + next_metro_min
    
    if next_metro_t > end_t_min:
        return ("No service available")
    return min_to_hr(next_metro_t)

def route_(graph, start , end, sttn_to_line):

    if start not in sttn_to_line or end not in sttn_to_line:
        return None
    
    seq = [(start, [start])]
    visited = {start}    
    while seq:
        current, path = seq.pop(0)        
        if current == end:
            return path        
        if current in graph:
            for neighbor in graph[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    seq.append((neighbor, path + [neighbor]))    
    return None

def fare_val(path, sttn_to_line):
    if not path or len(path) < 2:
        return 0
    
    sttns = len(path) - 1
    interchange = 0    
    for i in range(len(path) - 1):
        l1 = (sttn_to_line[path[i]] if path[i] in sttn_to_line else None)
        l2 = (sttn_to_line[path[i+1]] if path[i+1] in sttn_to_line else None)
        if l1 != l2:
            interchange += 1
    
    if sttns < 2:
        fare = 10
    elif sttns < 12:
        fare = 30
    elif sttns < 20:
        fare = 40
    else:
        fare = 50
    
    fare = fare + (interchange*10)
    return (fare)


def funct_plan(graph, sttn_to_line, src_sttn , dstn_sttn , current_t):
    path = route_(graph, src_sttn, dstn_sttn, sttn_to_line)
    total_t = 0
    current_min = hr_to_min(current_t)
    start_t_min = hr_to_min("06:00")
    if not path:
        print("Route Not Found")
        return        
    
    for i in range(len(path) - 1):
        if path[i] in graph and path[i+1] in graph[path[i]]:
            total_t += graph[path[i]][path[i+1]]

    if current_min < start_t_min or current_min > hr_to_min("23:00"):
        print("No service available")
        return
    
    next_metro = next_metro_t_(src_sttn, current_t, graph, sttn_to_line)
    if next_metro == "Station not found" or next_metro == "No service available":
        print(next_metro)
        return    
    print(f"Route from {src_sttn} to {dstn_sttn}")
    print(f"Start: {src_sttn} ({sttn_to_line.get(src_sttn)})")
    print(f"Next metro at {next_metro}")
    print("Journey:")
    
    next_metro_min = hr_to_min(next_metro)
    current_sttn = src_sttn
    i = 0
    for next_sttn in path[1:]:
        if current_sttn in graph and next_sttn in graph[current_sttn]:
            time1 = graph[current_sttn][next_sttn]
            next_metro_min += time1

            if current_sttn in sttn_to_line:
                l1 = sttn_to_line[current_sttn]
            else:
                l1 = None

            if next_sttn in sttn_to_line:
                l2 = sttn_to_line[next_sttn]
            else:
                l2 = None

            i = i+ 1
            if l1 != l2:
                print(f"  {i}. Arrive at {next_sttn} at {min_to_hr(next_metro_min)} ({l1})")
                print(f"     TRANSFER to {l2}")
                interchange_time = 3
                next_metro_min += interchange_time
                next_metro_at_sttn = next_metro_t_(next_sttn, min_to_hr(next_metro_min), graph, sttn_to_line)
                print(f"     Next {l2} departs at {next_metro_at_sttn}")
                next_metro_min = hr_to_min(next_metro_at_sttn)
            else:
                print(f"  {i}. {next_sttn} - {min_to_hr(next_metro_min)}")
            current_sttn = next_sttn    

    fare = fare_val(path, sttn_to_line)
    print(f"Total travel time: {total_t} min")
    print(f"Fare: Rs {fare}")


def subsequent_metro_show(graph, sttn_to_line, sttn, current_t):
    if sttn not in sttn_to_line:
        print("Station not found")
        return
    
    next_metro = next_metro_t_(sttn, current_t, graph, sttn_to_line)    
    if next_metro == "Station not found" or next_metro == "No service available":
        print(next_metro)
        return    
    print(f"Station: {sttn}")
    print(f"Line: {sttn_to_line.get(sttn)}")
    print(f"Current time: {current_t}")
    print(f"Next metro: {next_metro}")
    
    current_min = hr_to_min(current_t)
    start_t_min = hr_to_min("06:00")
    end_t_min = hr_to_min("23:00")
    if current_min < start_t_min or current_min > end_t_min:
        print("No service available")
        return
    
    total_t_min = current_min - start_t_min
    current_hr = current_min // 60
    freq1 = freq(current_hr)
    subsequent_metroes = []

    for i in range(1, 4):
        next_metro_min = ((total_t_min // freq1) + i) * freq1
        next_metro_t = start_t_min + next_metro_min
        if next_metro_t <= end_t_min:
            subsequent_metroes.append(min_to_hr(next_metro_t))
    
    if subsequent_metroes:
        print(f"Subsequent metros at: {', '.join(subsequent_metroes)}")


if __name__ == "__main__":
    graph, sttn_to_line = load_data(r"metro_data.txt")
    
    print("Mode 1: Metro Timing Module")
    print("Mode 2: Ride Journey Planner")
    mode = int(input("Enter mode: "))
    
    if mode == 2:
        src_sttn = input("Source sttn : ")
        dstn_sttn = input("Destination sttn : ")
        current_time = input("Time (HH:MM) : ")
        funct_plan(graph, sttn_to_line, src_sttn, dstn_sttn, current_time)
    elif mode == 1:
        sttn = input("Station Name : ")
        time = input("Time (HH:MM) : ")
        subsequent_metro_show(graph, sttn_to_line, sttn, time)