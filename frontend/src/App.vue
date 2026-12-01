<template>
  <div class="min-h-screen flex flex-col font-brand text-gray-900 bg-white" :style="{ '--header-height': `${headerHeight}px` }">
    <!-- Header Block -->
    <header
      ref="headerRef"
      class="sticky top-0 z-50 border-b border-[#e6ddd0]/80 text-gray-900 shadow-[0_8px_24px_-22px_rgba(43,36,29,0.5)] backdrop-blur-xl transition-[background-color,box-shadow] duration-300"
      :class="isPageScrolled ? 'bg-white/65' : 'bg-white/95'"
    >
      <!-- Scrolling admin ticker: Admin → Store settings → Top scrolling messages.
           One message per line, loops seamlessly; hidden when disabled or empty. -->
      <div v-if="site.tickerEnabled && site.tickerMessages.length" class="bg-gradient-brand text-white overflow-hidden" role="marquee" aria-label="Store announcements">
        <div
          class="ticker-track flex items-center whitespace-nowrap py-0 h-8 will-change-transform"
          :style="{ animationDuration: `${site.tickerSpeed}s` }"
        >
          <span v-for="(msg, i) in [...site.tickerMessages, ...site.tickerMessages]" :key="i" class="mx-8 text-[11px] font-medium tracking-wide inline-flex items-center gap-8">
            {{ msg }} <span aria-hidden="true">✦</span>
          </span>
        </div>
      </div>
      <div class="relative mx-auto flex h-16 max-w-[1600px] items-center justify-between px-2 sm:h-[4.5rem] sm:px-4 md:h-20 md:px-6">
        <div class="flex min-w-0 items-center">
          <button
            @click.stop="toggleCategoryMenu"
            @mouseenter="openCategoryMenuOnHover"
            @mouseleave="scheduleCategoryMenuClose"
            class="header-icon-button flex h-10 w-10 shrink-0 items-center justify-center rounded-full border border-[#e6ddd0] bg-[#fbf8f2] text-[#342c24] transition-colors hover:border-[#cbb58e] hover:bg-[#f3ece0] hover:text-[#765a2c] focus-visible:bg-[#f3ece0] focus-visible:text-[#765a2c]"
            :aria-expanded="isCatMenuOpen"
            aria-label="Open category menu"
            aria-controls="category-menu"
          >
            <svg class="icon-motion h-[18px] w-[18px]" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"></path>
            </svg>
          </button>
        </div>

        <router-link to="/" aria-label="Maims — go to homepage" class="brand-mark-link absolute left-1/2 flex -translate-x-1/2 items-center justify-center">
          <img
            v-if="site.logoUrl"
            :src="site.logoUrl"
            :alt="site.storeName + ' logo'"
            class="brand-mark-image block h-12 w-[min(13rem,calc(100vw-15.5rem))] object-contain sm:h-[60px] sm:w-[min(24rem,calc(100vw-22rem))] md:h-[72px] md:w-[min(28rem,calc(100vw-22rem))]"
          />
          <svg v-else class="brand-mark-image block h-12 w-12 sm:h-[60px] sm:w-[60px] md:h-[72px] md:w-[72px]" viewBox="0 0 40 40" fill="none" aria-hidden="true">
            <defs>
              <linearGradient id="maimsLogoGradMobile" x1="0" y1="0" x2="1" y2="1">
                <stop offset="0" stop-color="#111111" />
                <stop offset="1" stop-color="#555555" />
              </linearGradient>
            </defs>
            <rect width="40" height="40" fill="url(#maimsLogoGradMobile)" />
            <path d="M13 27.5V12.5L20 22.5L27 12.5V27.5" stroke="#FFFFFF" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" />
          </svg>
        </router-link>
        <div class="flex shrink-0 items-center justify-end gap-0.5 sm:gap-1">
          <router-link to="/wishlist" class="header-icon-button relative flex h-9 w-9 items-center justify-center rounded-full border border-transparent text-[#342c24] transition-colors hover:border-[#e6ddd0] hover:bg-[#fbf8f2] hover:text-[#765a2c] sm:h-10 sm:w-10" aria-label="Wishlist">
            <svg class="icon-motion h-5 w-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.7" d="M20.8 8.8c0 5.2-8.8 10.1-8.8 10.1S3.2 14 3.2 8.8A4.3 4.3 0 0 1 12 6.9a4.3 4.3 0 0 1 8.8 1.9Z"></path>
            </svg>
            <span v-if="wishlistStore.count" class="absolute -top-0.5 -right-0.5 bg-black text-white text-[9px] min-w-4 h-4 px-1 flex items-center justify-center font-semibold">
              {{ wishlistStore.count }}
            </span>
          </router-link>

          <router-link to="/cart" class="header-icon-button relative flex h-9 w-9 items-center justify-center rounded-full border border-transparent text-[#342c24] transition-colors hover:border-[#e6ddd0] hover:bg-[#fbf8f2] hover:text-[#765a2c] sm:h-10 sm:w-10" aria-label="View cart">
            <svg class="icon-motion h-5 w-5 md:h-6 md:w-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4Z" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"></path>
              <path d="M3 6h18" stroke-width="2" stroke-linecap="round"></path>
              <path d="M16 10a4 4 0 0 1-8 0" stroke-width="2" stroke-linecap="round"></path>
            </svg>
            <span v-if="cartStore.cartTotalLength > 0" class="absolute -top-0.5 -right-0.5 bg-black text-white text-[9px] min-w-4 h-4 px-1 flex items-center justify-center font-semibold">
              {{ cartStore.cartTotalLength }}
            </span>
          </router-link>

          <!-- Account menu -->
          <div class="relative">
            <button @click.stop="isAccountOpen = !isAccountOpen" class="header-icon-button flex h-9 w-9 items-center justify-center rounded-full border border-transparent text-[#342c24] transition-colors hover:border-[#e6ddd0] hover:bg-[#fbf8f2] hover:text-[#765a2c] sm:h-10 sm:w-10" aria-label="Account menu" :aria-expanded="isAccountOpen">
              <svg class="icon-motion h-5 w-5 md:h-6 md:w-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"></path>
              </svg>
            </button>
            <div v-if="isAccountOpen" class="absolute right-0 z-50 mt-2 w-48 overflow-hidden border border-black/15 bg-white py-1.5 text-gray-900 shadow-xl">
              <template v-if="auth.isAuthenticated">
                <p class="border-b border-gray-100 px-4 py-2 text-xs font-bold uppercase tracking-wider text-gray-400">Hi, {{ auth.username }}</p>
                <router-link to="/profile" class="block px-4 py-2 text-sm hover:bg-gray-100">Profile</router-link>
                <router-link to="/order-history" class="block px-4 py-2 text-sm hover:bg-gray-100">Orders</router-link>
                <button @click.stop="logout" class="block w-full px-4 py-2 text-left text-sm font-semibold text-red-600 hover:bg-gray-50">Log Out</button>
              </template>
              <template v-else>
                <router-link to="/log-in" class="block px-4 py-2 text-sm font-semibold hover:bg-gray-100">Log In</router-link>
                <router-link to="/sign-up" class="block px-4 py-2 text-sm hover:bg-gray-100">Sign Up</router-link>
              </template>
            </div>
          </div>
        </div>
      </div>
    </header>

    <div
      v-if="isCatMenuOpen"
      class="fixed inset-x-0 bottom-0 z-[60] bg-transparent"
      :style="{ top: `${headerHeight}px` }"
      @click.self="closeCategoryMenu"
      @mouseenter="clearCategoryMenuClose"
      @mouseleave="scheduleCategoryMenuClose"
    >
      <aside id="category-menu" class="flex h-full w-[min(88vw,24rem)] flex-col overflow-y-auto border-r border-black/10 bg-white/95 px-4 py-5 text-gray-900 shadow-2xl backdrop-blur-2xl sm:w-[min(75vw,28rem)] sm:px-7 lg:w-[min(34vw,30rem)]" aria-label="Shop categories">
        <form @submit.prevent="submitSidebarSearch" class="mb-5">
          <label for="sidebar-product-search" class="sr-only">Search products</label>
          <div class="flex items-center rounded-xl border border-[#d9cdbb] bg-[#f3ece0] px-3 shadow-inner transition focus-within:border-[#a88958] focus-within:ring-2 focus-within:ring-[#a88958]/20">
            <svg class="icon-motion h-5 w-5 shrink-0 text-[#765a2c]" fill="none" stroke="currentColor" viewBox="0 0 24 24" aria-hidden="true">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.8" d="m21 21-4.35-4.35M17 10.5a6.5 6.5 0 1 1-13 0 6.5 6.5 0 0 1 13 0Z"></path>
            </svg>
            <input
              id="sidebar-product-search"
              v-model="sidebarSearchQuery"
              type="search"
              placeholder="Search products"
              class="h-12 min-w-0 flex-1 bg-transparent px-3 text-sm text-gray-900 outline-none placeholder:text-gray-500"
            />
            <button type="submit" class="rounded-lg bg-[#2b241d] px-3 py-2 text-xs font-semibold text-white transition hover:bg-[#765a2c] focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-[#a88958]">
              Search
            </button>
          </div>
        </form>
        <div class="flex items-center justify-between border-b border-black/10 pb-3">
          <h2 class="font-semibold uppercase tracking-[0.16em] text-sm">Shop</h2>
          <div ref="currencyPickerRef" class="relative select-none">
            <button
              @click.stop="isCurrencyOpen = !isCurrencyOpen"
              class="flex min-h-10 items-center gap-2 rounded-full border border-[#d9cdbb] bg-[#fbf8f2] px-3 text-xs font-semibold text-[#51463b] transition hover:border-[#a88958] hover:bg-[#f3ece0]"
              :aria-label="`Change currency, currently ${cartStore.currentCurrency}`"
              :aria-expanded="isCurrencyOpen"
            >
              <span class="text-base leading-none">{{ countryFlag }}</span>
              <span>{{ cartStore.currentCurrency }}</span>
              <svg class="icon-motion h-3.5 w-3.5" :class="isCurrencyOpen ? 'rotate-180' : ''" fill="none" stroke="currentColor" viewBox="0 0 24 24" aria-hidden="true">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="m6 9 6 6 6-6"></path>
              </svg>
            </button>
            <div v-if="isCurrencyOpen" class="absolute right-0 top-full z-[70] mt-2 w-48 rounded-xl border border-black/10 bg-white py-1.5 text-gray-900 shadow-xl">
              <p class="border-b border-black/10 px-3 py-1.5 text-[10px] font-semibold uppercase tracking-wider text-gray-500">Currency</p>
              <button
                v-for="c in currencies"
                :key="c.code"
                @click.stop="setCurrency(c.code)"
                class="flex min-h-11 w-full items-center justify-between px-3 py-2 text-left text-sm transition-colors hover:bg-[#f3ece0] focus-visible:bg-[#f3ece0]"
              >
                <span>{{ currencyFlag(c) }} {{ c.code }} ({{ c.symbol }})</span>
                <span v-if="c.code === cartStore.currentCurrency" class="font-bold text-[#765a2c]" aria-hidden="true">✓</span>
              </button>
            </div>
          </div>
          <button class="flex h-11 w-11 items-center justify-center rounded-full border border-black/15 text-xl transition-colors hover:bg-black hover:text-white focus-visible:bg-black focus-visible:text-white" @click="closeCategoryMenu" aria-label="Close category menu">×</button>
        </div>
        <nav class="flex-1 py-3">
        <router-link to="/all-products" class="block rounded-md border-b border-black/10 px-3 py-3 text-sm font-medium transition-colors hover:bg-black/5 focus-visible:bg-black/5 active:bg-black/10" @click="closeCategoryMenu">All Products</router-link>
        <router-link to="/new-arrivals" class="block rounded-md border-b border-black/10 px-3 py-3 text-sm font-medium transition-colors hover:bg-black/5 focus-visible:bg-black/5 active:bg-black/10" @click="closeCategoryMenu">New Arrivals</router-link>
          <CategoryMenuItem
            v-for="category in navCats"
            :key="category.slug"
            :category="category"
            root
            class="border-b border-black/10 py-1"
            @navigate="closeCategoryMenu"
          />
        </nav>
        <div class="mt-3 border-t border-black/15 pt-4">
          <p class="mb-2 text-[10px] font-semibold uppercase tracking-[0.18em] text-gray-500">Account</p>
          <template v-if="auth.isAuthenticated">
            <p class="mb-2 text-sm">Signed in as {{ auth.username }}</p>
            <router-link to="/profile" class="flex min-h-11 items-center rounded-md px-3 py-2 text-sm transition-colors hover:bg-black/5 focus-visible:bg-black/5 active:bg-black/10" @click="closeCategoryMenu">Profile</router-link>
            <router-link to="/order-history" class="flex min-h-11 items-center rounded-md px-3 py-2 text-sm transition-colors hover:bg-black/5 focus-visible:bg-black/5 active:bg-black/10" @click="closeCategoryMenu">Orders</router-link>
            <button @click="logout" class="flex min-h-11 items-center rounded-md px-3 py-2 text-sm font-medium underline transition-colors hover:bg-black/5 focus-visible:bg-black/5 active:bg-black/10">Log Out</button>
          </template>
          <template v-else>
            <router-link to="/log-in" class="mr-3 inline-flex min-h-11 items-center rounded-md px-3 py-2 text-sm font-medium underline transition-colors hover:bg-black/5 focus-visible:bg-black/5 active:bg-black/10" @click="closeCategoryMenu">Log In</router-link>
            <router-link to="/sign-up" class="inline-flex min-h-11 items-center rounded-md px-3 py-2 text-sm underline transition-colors hover:bg-black/5 focus-visible:bg-black/5 active:bg-black/10" @click="closeCategoryMenu">Sign Up</router-link>
          </template>
          <div v-if="site.socialLinks.length || site.whatsappEnabled" class="mt-4 flex items-center gap-3" aria-label="Social media links">
            <span class="mr-1 text-[10px] font-semibold uppercase tracking-[0.16em] text-gray-500">Follow</span>
            <a
              v-for="link in site.socialLinks"
              :key="`sidebar-${link.key}`"
              :href="link.url"
              target="_blank"
              rel="noopener noreferrer"
              :aria-label="link.label"
              :title="link.label"
              class="flex h-9 w-9 items-center justify-center rounded-full border border-black/15 text-gray-700 transition hover:bg-black hover:text-white"
            ><SocialIcon :name="link.key" class="h-4 w-4" /></a>
            <a
              v-if="site.whatsappEnabled"
              :href="site.whatsappBaseLink"
              target="_blank"
              rel="noopener noreferrer"
              aria-label="WhatsApp"
              title="WhatsApp"
              class="flex h-9 w-9 items-center justify-center rounded-full border border-black/15 text-gray-700 transition hover:bg-black hover:text-white"
            ><SocialIcon name="whatsapp" class="h-4 w-4" /></a>
          </div>
        </div>
        <div class="mt-auto flex justify-center border-t border-black/10 pt-5">
          <BrandLogo size="sm" class="justify-center" />
        </div>
      </aside>
    </div>

    <!-- Full-width content (no sidebar gutter) -->
    <div class="mx-auto w-full flex-1" :class="route.path === '/' ? 'max-w-none' : 'max-w-[1600px]'">
      <!-- Main Display Route Target Space Slot -->
      <main class="storefront-main w-full min-w-0" :class="route.path === '/' ? 'storefront-main-home' : 'storefront-main-page px-4 py-6 sm:px-6'">
        <router-view />
      </main>
    </div>

    <!-- Footer -->
    <footer class="site-footer border-t border-white/10 bg-slate-950/90 px-4 pt-10 pb-6 font-brand text-sm text-slate-200 backdrop-blur-xl sm:px-6">
      <div class="max-w-7xl mx-auto grid grid-cols-2 md:grid-cols-4 lg:grid-cols-5 gap-8 pb-8 border-b border-white/10">
        <div class="col-span-2 lg:col-span-2">
          <BrandLogo size="sm" light />
          <!-- About line: Admin → Site settings → Brand & header → Footer about -->
          <p class="mt-3 max-w-xs text-[13px] leading-relaxed text-slate-200">{{ site.footerAbout }}</p>
          <!-- Newsletter (shown only when Admin → Customer notification settings allow it) -->
          <form v-if="site.newsletterSignupEnabled" @submit.prevent="subscribeNewsletter" class="mt-4 max-w-xs">
            <div class="flex gap-2">
              <input
                v-model="newsletterEmail"
                type="email" required placeholder="Email address" aria-label="Email address"
                class="flex-1 min-w-0 bg-white/10 border border-white/30 rounded-full px-4 py-2.5 text-white placeholder:text-slate-300 outline-none focus:border-white focus:ring-2 focus:ring-white/30 transition"
              />
              <button class="shrink-0 bg-gradient-brand text-white text-xs font-extrabold uppercase tracking-wider px-4 py-2.5 rounded-full hover:brightness-110 transition active:scale-95">
                {{ newsletterDone ? '✓ Joined' : 'Join' }}
              </button>
            </div>
            <p v-if="newsletterDone" class="text-emerald-400 text-xs font-semibold mt-2">You're on the list — welcome!</p>
            <p v-else-if="newsletterError" class="text-rose-400 text-xs font-semibold mt-2">{{ newsletterError }}</p>
          </form>
        </div>
        <nav aria-label="Shop">
          <p class="text-[11px] font-extrabold uppercase tracking-[0.2em] text-slate-300 mb-3">Shop</p>
          <ul class="space-y-2 font-medium">
            <li><router-link to="/all-products" class="hover:text-white transition">All products</router-link></li>
            <li><router-link to="/new-arrivals" class="hover:text-white transition">New arrivals</router-link></li>
            <li><router-link to="/cart" class="hover:text-white transition">Shopping bag</router-link></li>
            <li><router-link to="/order-history" class="hover:text-white transition">Track order</router-link></li>
          </ul>
        </nav>
        <nav aria-label="Support">
          <p class="text-[11px] font-extrabold uppercase tracking-[0.2em] text-slate-300 mb-3">Support</p>
          <ul class="space-y-2 font-medium">
            <li v-for="legal in LEGAL_LINKS" :key="legal.hash">
              <router-link :to="`/legal#${legal.hash}`" class="hover:text-white transition">{{ legal.label }}</router-link>
            </li>
            <li v-if="brand.supportEmail"><a :href="`mailto:${brand.supportEmail}`" class="hover:text-white transition">{{ brand.supportEmail }}</a></li>
            <li class="text-slate-300 text-xs pt-1">{{ site.storeName }} · {{ brand.domain }}</li>
          </ul>
        </nav>
        <div>
          <p class="text-[11px] font-extrabold uppercase tracking-[0.2em] text-slate-300 mb-3">Follow</p>
          <div class="flex flex-wrap gap-2">
            <!-- Social links — styled like header cart/wishlist/account icons -->
            <a v-for="link in site.socialLinks" :key="link.key" :href="link.url" target="_blank" rel="noopener" :title="link.label" class="w-9 h-9 rounded-full bg-white/10 hover:bg-white/25 flex items-center justify-center transition"><SocialIcon :name="link.key" class="w-4 h-4 text-white" /></a>
            <a v-if="site.whatsappEnabled" :href="site.whatsappBaseLink" target="_blank" rel="noopener" title="WhatsApp Chat" class="w-9 h-9 rounded-full bg-white/10 hover:bg-white/25 flex items-center justify-center transition"><SocialIcon name="whatsapp" class="w-4 h-4 text-white" /></a>
          </div>
          <div class="mt-4 text-xs leading-relaxed text-slate-300">
            <p>Secure checkout</p>
            <div v-if="site.stripeEnabled" class="mt-2 flex items-center gap-2" aria-label="Accepted cards: Stripe, Visa, Mastercard">
              <span class="rounded bg-[#635bff] px-2 py-1 text-[11px] font-bold tracking-tight text-white">stripe</span>
              <span class="rounded bg-white px-2 py-1 font-bold italic tracking-tight text-[#1434cb]">VISA</span>
              <svg class="h-[26px] w-[42px] rounded bg-white px-1" viewBox="0 0 42 26" role="img" aria-label="Mastercard">
                <circle cx="17" cy="13" r="8" fill="#EB001B" />
                <circle cx="25" cy="13" r="8" fill="#F79E1B" fill-opacity="0.92" />
              </svg>
            </div>
            <p v-if="site.paypalEnabled || site.whatsappEnabled" class="mt-2">
              <span v-if="site.paypalEnabled">PayPal</span><span v-if="site.paypalEnabled && site.whatsappEnabled"> · </span><span v-if="site.whatsappEnabled">WhatsApp</span>
            </p>
            <p v-if="!site.stripeEnabled && !site.paypalEnabled && !site.whatsappEnabled">Contact us to order</p>
          </div>
        </div>
      </div>
      <form
        v-if="site.contactFormEnabled"
        @submit.prevent="sendContactMessage"
        class="mx-auto grid max-w-7xl grid-cols-1 gap-3 border-b border-white/10 py-7 sm:grid-cols-2 sm:gap-4"
        aria-labelledby="footer-contact-title"
      >
        <div class="sm:col-span-2">
          <h2 id="footer-contact-title" class="text-[11px] font-extrabold uppercase tracking-[0.2em] text-slate-300">Contact us</h2>
          <p class="mt-1 text-xs text-slate-300">Send us a message and our team will get back to you.</p>
        </div>
        <label class="sr-only" for="footer-contact-name">Your name</label>
        <input
          id="footer-contact-name"
          v-model="contactName"
          type="text"
          maxlength="120"
          required
          autocomplete="name"
          placeholder="Your name"
          class="min-w-0 rounded-lg border border-white/25 bg-white/10 px-4 py-3 text-white placeholder:text-slate-300 outline-none focus:border-white focus:ring-2 focus:ring-white/30 disabled:opacity-60"
          :disabled="contactSubmitting || contactDone"
        />
        <label class="sr-only" for="footer-contact-email">Your email</label>
        <input
          id="footer-contact-email"
          v-model="contactEmail"
          type="email"
          maxlength="254"
          required
          autocomplete="email"
          placeholder="Your email"
          class="min-w-0 rounded-lg border border-white/25 bg-white/10 px-4 py-3 text-white placeholder:text-slate-300 outline-none focus:border-white focus:ring-2 focus:ring-white/30 disabled:opacity-60"
          :disabled="contactSubmitting || contactDone"
        />
        <label class="sr-only" for="footer-contact-message">Your message</label>
        <textarea
          id="footer-contact-message"
          v-model="contactMessage"
          maxlength="5000"
          required
          rows="4"
          placeholder="How can we help?"
          class="min-w-0 resize-y rounded-lg border border-white/25 bg-white/10 px-4 py-3 text-white placeholder:text-slate-300 outline-none focus:border-white focus:ring-2 focus:ring-white/30 disabled:opacity-60 sm:col-span-2"
          :disabled="contactSubmitting || contactDone"
        ></textarea>
        <div class="flex flex-wrap items-center gap-4 sm:col-span-2">
          <button
            type="submit"
            :disabled="contactSubmitting || contactDone"
            class="rounded-full bg-white px-5 py-2.5 text-xs font-extrabold uppercase tracking-wider text-slate-900 transition hover:bg-slate-200 disabled:cursor-not-allowed disabled:opacity-60"
          >
            {{ contactSubmitting ? 'Sending…' : contactDone ? 'Message sent' : 'Send message' }}
          </button>
          <p v-if="contactDone" role="status" class="text-xs font-semibold text-emerald-400">Thanks — your message has been sent.</p>
          <p v-else-if="contactError" role="alert" class="text-xs font-semibold text-rose-400">{{ contactError }}</p>
        </div>
      </form>
      <div class="max-w-7xl mx-auto pt-5 flex flex-col sm:flex-row items-center justify-between gap-2 text-xs text-slate-300">
        <span class="font-semibold">© {{ new Date().getFullYear() }} {{ site.storeName }} · All rights reserved</span>
        <span class="text-slate-300">{{ site.footerBottomNote }}</span>
      </div>
    </footer>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onBeforeUnmount, watch } from 'vue'
import axios from 'axios'
import { useRouter, useRoute } from 'vue-router'
import { useCartStore, CURRENCIES } from './stores/cart'
import { useAuthStore } from './stores/auth'
import { useSiteStore } from './stores/site'
import { useWishlistStore } from './stores/wishlist'
import BrandLogo from './components/BrandLogo.vue'
import SocialIcon from './components/SocialIcon.vue'
import CategoryMenuItem from './components/CategoryMenuItem.vue'
import { BRAND_CONFIG } from './brand.config'

const router = useRouter()
const route = useRoute()
const cartStore = useCartStore()
const auth = useAuthStore()
const site = useSiteStore()
const wishlistStore = useWishlistStore()
const brand = BRAND_CONFIG
const currencies = CURRENCIES

// Footer links into the dedicated /legal page (opens the matching tab).
const LEGAL_LINKS = [
  { label: 'Terms & Conditions', hash: 'legal-terms' },
  { label: 'Privacy', hash: 'legal-privacy' },
  { label: 'Licence', hash: 'legal-licence' },
]

const FLAGS = { EU: '🇪🇺', PT: '🇪🇺', PK: '🇵🇰', US: '🇺🇸', SE: '🇸🇪', BD: '🇧🇩' }
const activeRegion = computed(() => CURRENCIES.find((c) => c.code === cartStore.currentCurrency) || CURRENCIES[0])
const countryFlag = computed(() => FLAGS[activeRegion.value.country] || '🌍')

const isCurrencyOpen = ref(false)
const isAccountOpen = ref(false)
const isCatMenuOpen = ref(false)
const isPageScrolled = ref(false)
const navCats = ref([])
const headerRef = ref(null)
const currencyPickerRef = ref(null)
const headerHeight = ref(72)
const sidebarSearchQuery = ref('')
const newsletterEmail = ref('')
const newsletterDone = ref(false)
const newsletterError = ref('')
const contactName = ref('')
const contactEmail = ref('')
const contactMessage = ref('')
const contactSubmitting = ref(false)
const contactDone = ref(false)
const contactError = ref('')
let categoryMenuCloseTimer = null
let headerResizeObserver = null
let categoryMenuOpenedByHover = false

// Hand the address to the backend (POST /api/v1/newsletter/subscribe/), which
// re-checks the admin consent row and forwards it to the shop mailbox. The old
// localStorage-only version never reached the shop — it only claimed it did.
const subscribeNewsletter = async () => {
  if (!newsletterEmail.value || !newsletterEmail.value.includes('@')) return
  newsletterError.value = ''
  try {
    await axios.post('/api/v1/newsletter/subscribe/', { email: newsletterEmail.value })
    newsletterDone.value = true
    newsletterEmail.value = ''
  } catch (err) {
    newsletterError.value = err.response?.data?.error ||
      'Could not sign you up right now. Please try again later.'
  }
}

const sendContactMessage = async () => {
  contactError.value = ''
  contactSubmitting.value = true
  try {
    await axios.post('/api/v1/contact/', {
      name: contactName.value,
      email: contactEmail.value,
      message: contactMessage.value,
    })
    contactDone.value = true
    contactName.value = ''
    contactEmail.value = ''
    contactMessage.value = ''
  } catch (err) {
    contactError.value = err.response?.data?.error ||
      'Could not send your message right now. Please try again later.'
  } finally {
    contactSubmitting.value = false
  }
}

const currencyFlag = (currency) => FLAGS[currency.country] || '🌍'
const clearCategoryMenuClose = () => clearTimeout(categoryMenuCloseTimer)
const openCategoryMenu = () => {
  clearCategoryMenuClose()
  isCatMenuOpen.value = true
}
const openCategoryMenuOnHover = () => {
  if (window.matchMedia?.('(hover: hover) and (pointer: fine)').matches) {
    if (!isCatMenuOpen.value) categoryMenuOpenedByHover = true
    openCategoryMenu()
  }
}
const scheduleCategoryMenuClose = () => {
  clearCategoryMenuClose()
  categoryMenuCloseTimer = setTimeout(() => {
    isCatMenuOpen.value = false
    categoryMenuOpenedByHover = false
  }, 250)
}
const closeCategoryMenu = () => {
  clearCategoryMenuClose()
  isCatMenuOpen.value = false
  categoryMenuOpenedByHover = false
}
const toggleCategoryMenu = () => {
  if (isCatMenuOpen.value && categoryMenuOpenedByHover) {
    categoryMenuOpenedByHover = false
    clearCategoryMenuClose()
    return
  }
  if (isCatMenuOpen.value) closeCategoryMenu()
  else openCategoryMenu()
}
const updateHeaderHeight = () => {
  headerHeight.value = headerRef.value?.getBoundingClientRect().bottom || 0
}
const updatePageScroll = () => {
  isPageScrolled.value = window.scrollY > 24
}
const onDocumentClick = (event) => {
  if (!headerRef.value?.contains(event.target) && !currencyPickerRef.value?.contains(event.target)) {
    isCurrencyOpen.value = false
    isAccountOpen.value = false
  }
}
const onKeydown = (event) => {
  if (event.key === 'Escape') {
    isCurrencyOpen.value = false
    isAccountOpen.value = false
    closeCategoryMenu()
  }
}

watch(
  () => site.logoUrl,
  (logoUrl) => {
    const favicon = document.querySelector('link[rel="icon"]')
    if (favicon) favicon.href = logoUrl || '/favicon.svg'
  },
  { immediate: true }
)

// Close menus automatically when navigating paths
watch(() => route.path, () => {
  isCurrencyOpen.value = false
  isAccountOpen.value = false
  closeCategoryMenu()
})

const setCurrency = (curr) => {
  cartStore.setCurrency(curr)
  isCurrencyOpen.value = false
}

const submitSidebarSearch = () => {
  const query = sidebarSearchQuery.value.trim()
  isCatMenuOpen.value = false
  router.push({ path: '/search', query: query ? { q: query } : {} })
}

const logout = async () => {
  await auth.logout()
  isAccountOpen.value = false
  router.push('/')
}

onMounted(async () => {
  // Rehydrate user from token (page refresh safe)
  if (localStorage.getItem('token')) await auth.fetchMe()
  // Load admin-driven site settings (Facebook / WhatsApp / payment toggles)
  site.fetchSettings()
  // Hydrate wishlist from the server when signed in
  if (localStorage.getItem('token')) await wishlistStore.hydrate()
  // Hamburger category menu items
  try {
    const res = await axios.get('/api/v1/categories/')
    navCats.value = Array.isArray(res.data) ? res.data : []
  } catch (error) {
    console.error('Category menu could not load:', error)
  }
  updateHeaderHeight()
  updatePageScroll()
  if (headerRef.value && typeof ResizeObserver !== 'undefined') {
    headerResizeObserver = new ResizeObserver(updateHeaderHeight)
    headerResizeObserver.observe(headerRef.value)
  }
  window.addEventListener('resize', updateHeaderHeight)
  window.addEventListener('scroll', updatePageScroll, { passive: true })
  document.addEventListener('click', onDocumentClick)
  document.addEventListener('keydown', onKeydown)
})

onBeforeUnmount(() => {
  clearCategoryMenuClose()
  headerResizeObserver?.disconnect()
  window.removeEventListener('resize', updateHeaderHeight)
  window.removeEventListener('scroll', updatePageScroll)
  document.removeEventListener('click', onDocumentClick)
  document.removeEventListener('keydown', onKeydown)
})

// Hydrate wishlist whenever the user logs in mid-session (token appears).
watch(
  () => localStorage.getItem('token'),
  async (token) => {
    if (token) await wishlistStore.hydrate()
    else wishlistStore.clear()
  }
)
</script>