import os
import csv
import json

# ১. আপনার ফোল্ডারের লেটেস্ট স্ক্রিনশট অনুযায়ী সব .webp ইমেজের আইডি লিস্ট
all_pic_ids = {
    "10047", "10048", "10074", "10095", "10159", "10162", "10174", "10286", "10297", "10324", "10806", "10947", "10959", 
    "11063", "11091", "11095", "11114", "11148", "11167", "11259", "11473", "11475", "11519", "11532", "11618", "11624", 
    "11650", "11675", "11850", "11908", "11958", "11986", "12027", "12029", "12072", "12127", "12197", "12224", "12226", 
    "12336", "12375", "12383", "12385", "12401", "12403", "12427", "12429", "12434", "12479", "12480", "1251", "12682", 
    "12778", "12893", "12946", "13020", "13032", "13040", "13309", "13717", "13726", "13728", "13739", "13747", "13806", 
    "13812", "13867", "13904", "14010", "14078", "14124", "14201", "1424", "14325", "14327", "14344", "14639", "14640", 
    "14715", "14735", "14738", "14756", "14794", "14816", "14898", "14909", "14938", "14939", "14955", "14961", "1497", 
    "1498", "15047", "15162", "15174", "15226", "15227", "15229", "15256", "15270", "15296", "153", "15306", "15307", 
    "15397", "15400", "15401", "15402", "15403", "15462", "15467", "15554", "15577", "15584", "15589", "15615", "15641", 
    "15654", "15664", "15666", "15672", "15786", "15844", "15927", "15929", "15932", "15933", "15935", "16021", "16032", 
    "16037", "16257", "16288", "16306", "16315", "16318", "16320", "16321", "16327", "16329", "16332", "16338", "16347", 
    "16348", "16349", "16359", "16380", "16381", "16382", "16390", "16394", "16396", "16407", "16412", "16453", "16480", 
    "16489", "16518", "16524", "16568", "16576", "16589", "16597", "16603", "16631", "16636", "16637", "17057", "17067", 
    "17071", "17073", "17074", "17085", "17086", "17089", "17090", "17094", "17099", "17101", "17125", "17157", "17190", 
    "17193", "17195", "17196", "17207", "17211", "17212", "17225", "17236", "17237", "17248", "17259", "17263", "17270", 
    "17272", "17319", "17342", "17350", "17387", "17474", "17478", "17513", "17518", "17563", "17566", "17588", "17589", 
    "17590", "17591", "17592", "17656", "17706", "17712", "17721", "17725", "17743", "17745", "17755", "17763", "17764", 
    "17799", "17811", "17816", "17817", "17858", "17859", "17860", "17897", "17994", "18044", "18122", "18129", "18130", 
    "18131", "18132", "18154", "18158", "18164", "18169", "18183", "18186", "18191", "182", "18227", "18243", "18301", 
    "18303", "18376", "18422", "18516", "18520", "18521", "18522", "18654", "1866", "18670", "18693", "187", "18824", 
    "18877", "1892", "18925", "19037", "19041", "19159", "19305", "19379", "19391", "19392", "19396", "19422", "19424", 
    "19425", "19481", "19536", "19544", "19633", "19637", "19676", "19701", "19910", "19913", "19920", "19921", "19927", 
    "19929", "19964", "19966", "19972", "19995", "20333", "20336", "20436", "20535", "20564", "20747", "20770", "20848", 
    "21121", "21144", "21205", "21274", "21292", "21336", "21397", "21494", "21592", "21822", "21829", "21830", "2184", 
    "21921", "21929", "22271", "23016", "23017", "23268", "2360", "24065", "2458", "24595", "24597", "24598", "24651", 
    "25089", "25092", "25093", "25094", "25095", "25096", "25097", "25098", "25099", "2517", "25566", "25835", "25837", 
    "25841", "25842", "25845", "25846", "25847", "25849", "2591", "25977", "2602", "26235", "26834", "2862", "2976", 
    "3179", "327", "3403", "3432", "369", "382", "4053", "4057", "4519", "4724", "4739", "4784", "4990", 
    "5264", "5337", "5338", "5592", "6018", "6287", "6567", "6717", "6785", "6858", "7253", "7293", 
    "7307", "7333", "7387", "7394", "7400", "7408", "7413", "7449", "7458", "7821", "7840", "7957", 
    "9127", "9512", "9548", "9553", "9574", "9575", "9713"
}

csv_file = "player.1.csv"
json_file = "player_web_data.json"

# ২. ছবি ও কোড মিলিয়ে JSON জেনারেট করা
if os.path.exists(csv_file):
    print("[1/2] CSV ফাইল পাওয়া গেছে। ডাটা মিলানোর কাজ চলছে...")
    final_synced_data = []
    
    with open(csv_file, mode='r', encoding='utf-8') as infile:
        reader = csv.DictReader(infile)
        
        for row in reader:
            first_col_key = list(row.keys())[0]
            player_id = row[first_col_key].strip()
            
            # এক্সেল কোড যদি পিকচার কোড লিস্টের সাথে মিলে যায়
            if player_id in all_pic_ids:
                row['image_file'] = f"{player_id}.webp"
                final_synced_data.append(row)
                
    with open(json_file, mode='w', encoding='utf-8') as outfile:
        json.dump(final_synced_data, outfile, indent=4, ensure_ascii=False)
        
    print(f"-> সফলতা! মোট {len(final_synced_data)} টি প্লেয়ার কোড ও ছবির মিল পাওয়া গেছে এবং '{json_file}' তৈরি হয়েছে।")
else:
    print(f"-> এরর: '{csv_file}' ফাইলটি খুঁজে পাওয়া যায়নি! অনুগ্রহ করে এক্সেল ফাইলটি .csv ফরম্যাটে সেভ করে এখানে রাখুন।")

# ৩. ফ্রন্টএন্ড এর জন্য ডাইনামিক পোস্ট গ্রিড (index.html) তৈরি করা
print("[2/2] ওয়েবসাইটের পোস্ট ইন্টারফেস (index.html) তৈরি হচ্ছে...")
html_content = """<!DOCTYPE html>
<html lang="bn">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>DLS Live Database Showcase</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Poppins', sans-serif; }
        body { background-color: #0b0f19; color: #fff; padding: 30px 15px; }
        .header-section { text-align: center; margin-bottom: 40px; }
        h1 { color: #00ffcc; font-size: 32px; text-transform: uppercase; letter-spacing: 2px; text-shadow: 0 0 10px rgba(0,255,204,0.3); }
        p.desc { color: #6b7c96; margin-top: 5px; font-size: 14px; }
        
        /* সার্চ এরিয়া */
        .search-box { max-width: 600px; margin: 0 auto 40px auto; position: relative; }
        .search-box input { width: 100%; padding: 15px 25px; border: 2px solid #1f293d; border-radius: 30px; background: #131926; color: #fff; font-size: 16px; outline: none; transition: all 0.3s ease; box-shadow: 0 10px 25px rgba(0,0,0,0.3); }
        .search-box input:focus { border-color: #00ffcc; box-shadow: 0 0 15px rgba(0, 255, 204, 0.4); }

        /* পোস্ট গ্রিড */
        .grid-layout { display: grid; grid-template-columns: repeat(auto-fill, minmax(180px, 1fr)); gap: 25px; max-width: 1200px; margin: 0 auto; }
        
        /* প্রিমিয়াম প্লেয়ার পোস্ট কার্ড ডিজাইন */
        .post-card { background: #131926; border: 2px solid #1f293d; border-radius: 20px; padding: 20px 15px; text-align: center; box-shadow: 0 8px 20px rgba(0,0,0,0.4); transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1); position: relative; overflow: hidden; }
        .post-card:hover { transform: translateY(-8px); border-color: #00ffcc; box-shadow: 0 12px 30px rgba(0, 255, 204, 0.25); }
        
        /* ইমেজ কন্টেইনার */
        .avatar-wrap { width: 110px; height: 110px; margin: 0 auto 15px auto; border-radius: 50%; background: #0b0f19; padding: 4px; border: 3px solid #4a5d78; display: flex; align-items: center; justify-content: center; transition: all 0.3s; }
        .post-card img { width: 100%; height: 100%; border-radius: 50%; object-fit: cover; }
        
        /* ইনফো টেক্সট */
        .name-tag { font-size: 16px; font-weight: 700; color: #fff; margin-bottom: 6px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
        .id-tag { font-size: 12px; color: #6b7c96; margin-bottom: 12px; font-weight: 500; }
        .stat-badge { display: inline-block; padding: 6px 18px; border-radius: 50px; font-weight: bold; font-size: 13px; background: #1f293d; color: #00ffcc; letter-spacing: 0.5px; }

        /* ডাইনামিক স্টাইল (লেজেন্ডারি এবং রেয়ার কার্ড) */
        .legendary-card { border-color: #ffd700; background: linear-gradient(145deg, #131926, #261f05); }
        .legendary-card .avatar-wrap { border-color: #ffd700; box-shadow: 0 0 10px rgba(255,215,0,0.2); }
        .legendary-card .stat-badge { background: #ffd700; color: #000; }

        .rare-card { border-color: #007bff; background: linear-gradient(145deg, #131926, #05162b); }
        .rare-card .avatar-wrap { border-color: #007bff; }
        .rare-card .stat-badge { background: #007bff; color: #fff; }

        .empty-state { text-align: center; grid-column: 1 / -1; color: #6b7c96; font-size: 18px; padding: 4px 0; }
    </style>
</head>
<body>

    <div class="header-section">
        <h1>DLS Player Database Showcase</h1>
        <p class="desc">ছবি এবং কোড সিঙ্ক করা লাইভ পোস্ট প্যানেল</p>
    </div>

    <div class="search-box">
        <input type="text" id="liveSearch" placeholder="প্লেয়ার আইডি বা নাম লিখে সার্চ করুন...">
    </div>

    <div class="grid-layout" id="postGrid">
        </div>

    <script>
        let playersData = [];

        // ১. সেভ হওয়া JSON ফাইল ডাটা ফেচ করা হচ্ছে
        fetch('player_web_data.json')
            .then(res => res.json())
            .then(data => {
                playersData = data;
                renderPosts(playersData);
            })
            .catch(err => {
                document.getElementById('postGrid').innerHTML = `<p class="empty-state">ডাটা লোড করা যায়নি। নিশ্চিত করুন আপনার 'player_web_data.json' ফাইলটি সঠিক স্থানে আছে।</p>`;
            });

        // ২. ডাটাবেজ থেকে কার্ড/পোস্ট জেনারেট করার মেইন মেথড
        function renderPosts(items) {
            const grid = document.getElementById('postGrid');
            grid.innerHTML = "";

            if (items.length === 0) {
                grid.innerHTML = '<p class="empty-state">দুঃখিত, কোনো ম্যাচিং কোড বা প্লেয়ার পাওয়া যায়নি!</p>';
                return;
            }

            items.forEach(item => {
                const fName = item.FirstName || item.Name || 'Player';
                const lName = item.LastName || '';
                const fullName = `${fName} ${lName}`.trim();
                
                const itemKeys = Object.keys(item);
                const currentId = item[itemKeys[0]] || '';
                const ratingValue = parseInt(item.Rating || item.Overall || 0);

                // DLS এর মত গোল্ডেন এবং ব্লু বর্ডার কার্ড ডিফাইন
                let tierClass = "";
                if (ratingValue >= 80) {
                    tierClass = "legendary-card";
                } else if (ratingValue >= 70) {
                    tierClass = "rare-card";
                }

                // আপনার মেইন ডিরেক্টরির 'DLS 2 photo' ফোল্ডার পাথ
                const pictureUrl = `DLS 2 photo/${item.image_file}`;

                const postMarkup = `
                    <div class="post-card ${tierClass}">
                        <div class="avatar-wrap">
                            <img src="${pictureUrl}" onerror="this.src='https://via.placeholder.com/110/131926/ffffff?text=${currentId}'" alt="DLS Player">
                        </div>
                        <div class="name-tag" title="${fullName}">${fullName}</div>
                        <div class="id-tag">CODE / ID: ${currentId}</div>
                        <div class="stat-badge">Rating: ${ratingValue > 0 ? ratingValue : 'N/A'}</div>
                    </div>
                `;
                grid.innerHTML += postMarkup;
            });
        }

        // ৩. ইনস্ট্যান্ট লাইভ সার্চ ইঞ্জিন ফিল্টার
        document.getElementById('liveSearch').addEventListener('input', (event) => {
            const query = event.target.value.toLowerCase();
            const filteredResults = playersData.filter(p => {
                const checkFirstName = (p.FirstName || p.Name || '').toLowerCase();
                const checkLastName = (p.LastName || '').toLowerCase();
                const checkIdCode = String(Object.values(p)[0]).toLowerCase();
                
                return checkFirstName.includes(query) || checkLastName.includes(query) || checkIdCode.includes(query);
            });
            renderPosts(filteredResults);
        });
    </script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)
print("-> সফলতা! সুন্দর ইন্টারফেস সহ 'index.html' পোস্ট ফাইল তৈরি সম্পন্ন হয়েছে।")

