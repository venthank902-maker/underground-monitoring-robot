# Realistic Fire Animation
st.markdown("""
<div class="fire-scene">
    <div class="fire-title">🔥 TEMPERATURE HEAT ZONE</div>
    <div class="fire">
        <div class="flame flame-one"></div>
        <div class="flame flame-two"></div>
        <div class="flame flame-three"></div>
        <div class="flame flame-four"></div>
        <div class="flame flame-five"></div>
        <div class="fire-core"></div>
    </div>
    <p class="fire-caption">LIVE HEAT VISUALIZATION</p>
</div>

<style>
.fire-scene {
    text-align: center;
    padding: 20px;
}

.fire-title {
    color: #f97316;
    font-size: 22px;
    font-weight: bold;
    margin-bottom: 10px;
}

.fire {
    position: relative;
    width: 240px;
    height: 180px;
    margin: 15px auto;
    filter: drop-shadow(0 0 15px #ff5a00);
}

.flame {
    position: absolute;
    bottom: 15px;
    width: 65px;
    height: 125px;
    border-radius: 50% 50% 25% 25%;
    clip-path: polygon(
        50% 0%, 65% 25%, 100% 55%,
        85% 100%, 15% 100%, 0% 55%, 35% 25%
    );
    background: linear-gradient(
        to top, #ff2500, #ff7200, #ffd000
    );
    transform-origin: bottom center;
    animation: flameMove 0.65s infinite alternate;
}

.flame-one { left: 10px; height: 105px; }
.flame-two { left: 50px; height: 145px; animation-delay: .2s; }
.flame-three { left: 90px; height: 120px; animation-delay: .1s; }
.flame-four { left: 130px; height: 150px; animation-delay: .3s; }
.flame-five { left: 170px; height: 110px; animation-delay: .15s; }

.fire-core {
    position: absolute;
    bottom: 15px;
    left: 75px;
    width: 90px;
    height: 65px;
    border-radius: 50% 50% 25% 25%;
    background: radial-gradient(
        ellipse, #fff9b0, #ffd000, #ff7200
    );
    filter: blur(8px);
    animation: coreGlow .5s infinite alternate;
}

@keyframes flameMove {
    from {
        transform: scaleY(.85) rotate(-5deg);
    }
    to {
        transform: scaleY(1.15) rotate(5deg);
    }
}

@keyframes coreGlow {
    from { opacity: .65; transform: scale(.9); }
    to { opacity: 1; transform: scale(1.12); }
}

.fire-caption {
    color: #f97316;
    font-weight: bold;
    letter-spacing: 2px;
}
</style>
""", unsafe_allow_html=True)
