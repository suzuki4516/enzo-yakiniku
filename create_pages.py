#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os

# Header and Footer templates
header_template = '''<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="{description}">
    <title>{title} | 炎蔵 ENZŌ</title>

    <!-- Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@300;400;500;700;900&family=Noto+Serif+JP:wght@400;500;700;900&display=swap" rel="stylesheet">

    <!-- Styles -->
    <link rel="stylesheet" href="css/style.css">
    <link rel="stylesheet" href="css/additional.css">

    <!-- GSAP for animations -->
    <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/gsap.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/ScrollTrigger.min.js"></script>
</head>
<body>
    <!-- Header -->
    <header id="header" class="scrolled">
        <div class="header-container">
            <div class="logo">
                <a href="index.html">
                    <span class="logo-kanji">炎蔵</span>
                    <span class="logo-en">ENZŌ</span>
                </a>
            </div>
            <nav class="nav">
                <ul class="nav-list">
                    <li><a href="index.html"{home_active}>HOME</a></li>
                    <li><a href="menu.html"{menu_active}>MENU</a></li>
                    <li><a href="about.html"{about_active}>ABOUT</a></li>
                    <li><a href="access.html"{access_active}>ACCESS</a></li>
                    <li><a href="reserve.html" class="nav-reserve"{reserve_active}>RESERVE</a></li>
                </ul>
            </nav>
            <button class="hamburger" id="hamburger">
                <span></span>
                <span></span>
                <span></span>
            </button>
        </div>
    </header>

    <!-- Mobile Menu -->
    <div class="mobile-menu" id="mobileMenu">
        <nav class="mobile-nav">
            <ul>
                <li><a href="index.html">HOME</a></li>
                <li><a href="menu.html">MENU</a></li>
                <li><a href="about.html">ABOUT</a></li>
                <li><a href="access.html">ACCESS</a></li>
                <li><a href="reserve.html">RESERVE</a></li>
            </ul>
        </nav>
    </div>

    <!-- Page Header -->
    <section class="page-header">
        <div class="page-header-content">
            <h1 class="page-title">{page_title_en}</h1>
            <p class="page-subtitle">{page_title_ja}</p>
        </div>
    </section>

    <!-- Breadcrumb -->
    <div class="breadcrumb">
        <div class="container">
            <ul class="breadcrumb-list">
                <li><a href="index.html">HOME</a></li>
                <li>{page_title_en}</li>
            </ul>
        </div>
    </div>
'''

footer_template = '''
    <!-- CTA Section -->
    <section class="cta">
        <div class="container">
            <h2 class="cta-title">ご予約・お問い合わせ</h2>
            <p class="cta-text">
                お電話またはオンラインにてご予約を承っております。<br>
                お気軽にお問い合わせください。
            </p>
            <div class="cta-buttons">
                <a href="tel:0667890123" class="btn-cta btn-tel">
                    <span class="btn-icon">📞</span>
                    <span class="btn-text">06-6789-0123</span>
                </a>
                <a href="reserve.html" class="btn-cta btn-reserve-main">
                    <span class="btn-text">オンライン予約</span>
                </a>
            </div>
        </div>
    </section>

    <!-- Footer -->
    <footer class="footer">
        <div class="container">
            <div class="footer-content">
                <div class="footer-logo">
                    <span class="logo-kanji">炎蔵</span>
                    <span class="logo-en">ENZŌ</span>
                </div>
                <div class="footer-info">
                    <p class="footer-address">
                        〒542-0085 大阪府大阪市中央区心斎橋筋1-8-15 心斎橋ビル2F
                    </p>
                    <p class="footer-tel">
                        <a href="tel:0667890123">TEL: 06-6789-0123</a>
                    </p>
                    <div class="footer-sns">
                        <a href="https://www.instagram.com/enzo_yakiniku/" target="_blank" class="sns-link">
                            <span>Instagram</span>
                        </a>
                        <a href="https://line.me/R/ti/p/@enzo-osaka" target="_blank" class="sns-link">
                            <span>LINE</span>
                        </a>
                    </div>
                </div>
                <nav class="footer-nav">
                    <ul>
                        <li><a href="index.html">HOME</a></li>
                        <li><a href="menu.html">MENU</a></li>
                        <li><a href="about.html">ABOUT</a></li>
                        <li><a href="access.html">ACCESS</a></li>
                        <li><a href="reserve.html">RESERVE</a></li>
                    </ul>
                </nav>
            </div>
            <div class="footer-bottom">
                <p class="copyright">&copy; 2024 炎蔵 ENZŌ. All Rights Reserved.</p>
            </div>
        </div>
    </footer>

    <!-- Scripts -->
    <script src="js/script.js"></script>
</body>
</html>
'''

# About page content
about_content = '''
    <!-- About Section -->
    <section id="about" class="about">
        <div class="container">
            <div class="section-header">
                <h2 class="section-title">
                    <span class="title-en">OUR COMMITMENT</span>
                    <span class="title-ja">3つのこだわり</span>
                </h2>
            </div>
            <div class="about-items">
                <div class="about-item">
                    <div class="about-image">
                        <img src="images/about-meat.jpg" alt="厳選黒毛和牛">
                    </div>
                    <div class="about-content">
                        <h3 class="about-title">厳選黒毛和牛</h3>
                        <p class="about-text">
                            兵庫県産但馬牛、鹿児島県産黒毛和牛を中心に、<br>
                            店主自らが目利きした最高級A5ランクのみを使用。<br>
                            希少部位も豊富に取り揃えております。
                        </p>
                    </div>
                </div>
                <div class="about-item about-item-reverse">
                    <div class="about-image">
                        <img src="images/about-aging.jpg" alt="自社熟成庫">
                    </div>
                    <div class="about-content">
                        <h3 class="about-title">自社熟成庫</h3>
                        <p class="about-text">
                            温度・湿度を徹底管理した自社熟成庫で、<br>
                            肉の旨味を最大限に引き出します。<br>
                            熟成による深いコクと柔らかさをお楽しみください。
                        </p>
                    </div>
                </div>
                <div class="about-item">
                    <div class="about-image">
                        <img src="images/about-charcoal.jpg" alt="備長炭焼き">
                    </div>
                    <div class="about-content">
                        <h3 class="about-title">備長炭焼き</h3>
                        <p class="about-text">
                            最高級の備長炭を使用した炭火焼き。<br>
                            遠赤外線効果で肉の内側までじっくりと火を通し、<br>
                            表面は香ばしく、中はジューシーに焼き上げます。
                        </p>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Owner Section -->
    <section class="owner">
        <div class="container">
            <div class="section-header">
                <h2 class="section-title">
                    <span class="title-en">OWNER</span>
                    <span class="title-ja">店主紹介</span>
                </h2>
            </div>
            <div class="owner-content">
                <div class="owner-image">
                    <img src="https://images.unsplash.com/photo-1583394293214-28ded15ee548?w=400&h=500&fit=crop" alt="店主 遠藤蔵人">
                </div>
                <div class="owner-info">
                    <h3 class="owner-role">店主</h3>
                    <h2 class="owner-name">遠藤 蔵人<span class="owner-name-en">Kurato Endo</span></h2>
                    <p class="owner-text">
                        食肉卸業を営む家庭に生まれ、幼少期から肉の目利きを学ぶ。<br>
                        都内の有名焼肉店で8年間修行を積み、2019年に地元大阪で「炎蔵 ENZŌ」を開業。<br>
                        <br>
                        「一枚の肉に、すべてを込める」をモットーに、<br>
                        最高の黒毛和牛を最高の状態でお客様にお届けすることに情熱を注いでいます。
                    </p>
                </div>
            </div>
        </div>
    </section>

    <!-- Interior Section -->
    <section class="interior">
        <div class="container">
            <div class="section-header">
                <h2 class="section-title">
                    <span class="title-en">INTERIOR</span>
                    <span class="title-ja">店内</span>
                </h2>
            </div>
            <div class="interior-gallery">
                <div class="interior-item">
                    <img src="images/interior-counter.jpg" alt="カウンター席">
                    <p class="interior-caption">カウンター席</p>
                </div>
                <div class="interior-item">
                    <img src="images/interior-table.jpg" alt="テーブル席">
                    <p class="interior-caption">テーブル席</p>
                </div>
                <div class="interior-item">
                    <img src="images/interior-private.jpg" alt="半個室">
                    <p class="interior-caption">半個室（4〜6名様）</p>
                </div>
            </div>
        </div>
    </section>
'''

# Access page content
access_content = '''
    <!-- Access Section -->
    <section id="access" class="access">
        <div class="container">
            <div class="section-header">
                <h2 class="section-title">
                    <span class="title-en">SHOP INFORMATION</span>
                    <span class="title-ja">店舗情報</span>
                </h2>
            </div>
            <div class="access-content">
                <div class="access-map">
                    <iframe
                        src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3281.0194642837634!2d135.49888631521766!3d34.67234809456678!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x6000e71400000001%3A0x0!2z5aSn6Ziq5bqc5aSn6Ziq5biC5Lit5aSu5Yy65b-D6a2O5qmL562L77yR5LiB55uu77yY4oiS77yR77yV!5e0!3m2!1sja!2sjp!4v1234567890123!5m2!1sja!2sjp"
                        width="100%"
                        height="450"
                        style="border:0;"
                        allowfullscreen=""
                        loading="lazy"
                        referrerpolicy="no-referrer-when-downgrade">
                    </iframe>
                </div>
                <div class="access-info">
                    <div class="info-item">
                        <h3 class="info-label">店名</h3>
                        <p class="info-text">炎蔵 ENZŌ（えんぞう）</p>
                    </div>
                    <div class="info-item">
                        <h3 class="info-label">住所</h3>
                        <p class="info-text">
                            〒542-0085<br>
                            大阪府大阪市中央区心斎橋筋1-8-15<br>
                            心斎橋ビル2F
                        </p>
                    </div>
                    <div class="info-item">
                        <h3 class="info-label">アクセス</h3>
                        <p class="info-text">
                            地下鉄御堂筋線「心斎橋駅」より徒歩3分<br>
                            地下鉄長堀鶴見緑地線「心斎橋駅」より徒歩3分
                        </p>
                    </div>
                    <div class="info-item">
                        <h3 class="info-label">営業時間</h3>
                        <p class="info-text">
                            ディナー 17:00〜23:00<br>
                            （ラストオーダー 22:30）
                        </p>
                    </div>
                    <div class="info-item">
                        <h3 class="info-label">定休日</h3>
                        <p class="info-text">水曜日</p>
                    </div>
                    <div class="info-item">
                        <h3 class="info-label">席数</h3>
                        <p class="info-text">
                            48席<br>
                            （テーブル席32席、半個室16席）
                        </p>
                    </div>
                    <div class="info-item">
                        <h3 class="info-label">お問い合わせ</h3>
                        <p class="info-text">
                            <a href="tel:0667890123" class="tel-link">TEL: 06-6789-0123</a>
                        </p>
                    </div>
                </div>
            </div>
        </div>
    </section>
'''

# Reserve page content
reserve_content = '''
    <!-- Reserve Section -->
    <section id="reserve" class="reserve">
        <div class="container">
            <div class="section-header">
                <h2 class="section-title">
                    <span class="title-en">RESERVATION</span>
                    <span class="title-ja">ご予約方法</span>
                </h2>
            </div>
            <div class="reserve-content">
                <p class="reserve-text">
                    ご予約は以下の方法で承っております。<br>
                    コースメニューや半個室をご希望の方はお早めのご予約をおすすめいたします。
                </p>
                <div class="reserve-methods">
                    <div class="reserve-method">
                        <div class="method-icon">📞</div>
                        <h3 class="method-title">お電話</h3>
                        <p class="method-text">
                            <a href="tel:0667890123" class="method-link">06-6789-0123</a>
                        </p>
                        <p class="method-desc">営業時間内にお電話ください</p>
                    </div>
                    <div class="reserve-method">
                        <div class="method-icon">🌐</div>
                        <h3 class="method-title">ホットペッパーグルメ</h3>
                        <a href="#" class="btn-reserve" target="_blank">予約する</a>
                        <p class="method-desc">24時間オンライン予約可能</p>
                    </div>
                    <div class="reserve-method">
                        <div class="method-icon">💬</div>
                        <h3 class="method-title">LINE公式アカウント</h3>
                        <p class="method-text">@enzo-osaka</p>
                        <a href="https://line.me/R/ti/p/@enzo-osaka" class="btn-reserve" target="_blank">LINEで予約</a>
                        <p class="method-desc">お気軽にお問い合わせください</p>
                    </div>
                </div>
            </div>
        </div>
    </section>
'''

# Pages configuration
pages = {
    'about.html': {
        'title': 'こだわり・店主紹介',
        'description': '炎蔵 ENZŌのこだわり。厳選黒毛和牛、自社熟成庫、備長炭焼きへのこだわりと、店主 遠藤蔵人の紹介。',
        'page_title_en': 'ABOUT',
        'page_title_ja': '炎蔵のこだわり',
        'content': about_content,
        'active': 'about'
    },
    'access.html': {
        'title': 'アクセス・店舗情報',
        'description': '炎蔵 ENZŌのアクセス・店舗情報。大阪市中央区心斎橋、地下鉄心斎橋駅より徒歩3分。',
        'page_title_en': 'ACCESS',
        'page_title_ja': 'アクセス',
        'content': access_content,
        'active': 'access'
    },
    'reserve.html': {
        'title': 'ご予約',
        'description': '炎蔵 ENZŌのご予約。お電話、ホットペッパーグルメ、LINE公式アカウントにて承っております。',
        'page_title_en': 'RESERVE',
        'page_title_ja': 'ご予約',
        'content': reserve_content,
        'active': 'reserve'
    }
}

# Create pages
for filename, config in pages.items():
    # Set active navigation
    actives = {
        'home_active': '',
        'menu_active': '',
        'about_active': '',
        'access_active': '',
        'reserve_active': ''
    }
    actives[config['active'] + '_active'] = ' class="active"'

    # Generate page
    header = header_template.format(
        description=config['description'],
        title=config['title'],
        page_title_en=config['page_title_en'],
        page_title_ja=config['page_title_ja'],
        **actives
    )

    html = header + config['content'] + footer_template

    # Write file
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(html)

    print(f"Created: {filename}")

print("\nAll pages created successfully!")
