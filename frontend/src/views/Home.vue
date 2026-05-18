<template>
  <main class="page">
    <section class="hero" style="position:relative;overflow:hidden">
      <div style="max-width:850px;position:relative;z-index:2">
        <span class="badge">Smart Auto Platform</span>

        <h1>AutoSmart — інтелектуальна система автомобільних рішень</h1>

        <p>
          Система створена, щоб допомогти вам швидко знаходити авто, легко порівнювати варіанти, приймати обгрунтовані рішення та комфортно взаємодіяти з процесом купівлі або продажу. Усе це в одному сучасному сервісі!
        </p>

        <div style="display:flex;gap:12px;margin-top:24px;flex-wrap:wrap">
          <RouterLink to="/catalog"><button>Переглянути каталог</button></RouterLink>
          <RouterLink to="/login"><button class="secondary">Увійти в систему</button></RouterLink>
        </div>
      </div>
    </section>

    <section class="stats">
      <div><b>10+</b><span>автомобілів в системі</span></div>
      <div><b>75+</b><span>високий Smart Score</span></div>
      <div><b>4</b><span>статуси авто</span></div>
      <div><b>2</b><span>ролі доступу</span></div>
      <div><b>API</b><span>FastAPI + Vue.js</span></div>
    </section>

    <section class="manager-grid">
      <div class="panel">
        <h2>Швидкий та зручний пошук авто</h2>
        <p>
          Можливість легко знайти автомобіль за маркою, моделлю, ціною, типом кузова, паливом та іншими параметрами. Економія часу та одразу релевантні варіанти.
        </p>
      </div>

      <div class="panel">
        <h2>Розумна оцінка Smart Score</h2>
        <p>
          Система автоматично показує оцінку автомобіля, враховуючи рік випуску, пробіг, ціну, технічний стан і статус оголошення. Допомагає швидко зрозуміти вигідність пропозиції.
        </p>
      </div>

      <div class="panel">
        <h2>Особистий кабінет покупця та менеджера</h2>
        <p>
          Створіть власний кабінет для перегляду обраних автомобілів, подачі заявок і відстеження їх статусу. Наші менеджери отримають заявку та швидко її опрацюють у системі.
        </p>
      </div>

      <div class="panel">
        <h2>Аналітика та розуміння ринку</h2>
        <p>
          Отримуйте чітке бачення ринку: система показує попит, популярні моделі та ефективність продажів, допомагаючи швидко знаходити найвигідніші рішення та діяти впевнено.
        </p>
      </div>
    </section>

    <section class="panel">
      <h2>Ключові можливості AutoSmart</h2>

      <div class="row"><span>Зручний каталог автомобілів із фільтрами</span><b>✓</b></div>
      <div class="row"><span>Детальна сторінка кожного авто</span><b>✓</b></div>
      <div class="row"><span>Автоматичний Smart Score для оцінки авто</span><b>✓</b></div>
      <div class="row"><span>Онлайн-заявки від покупців</span><b>✓</b></div>
      <div class="row"><span>Власний кабінет</span><b>✓</b></div>
    </section>
  </main>
</template>