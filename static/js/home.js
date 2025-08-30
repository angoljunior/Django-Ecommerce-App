/*=============== CARD POPUP JS ===============*/
const modal = document.querySelectorAll('.modal'),
      cardBtn = document.querySelectorAll('.card__product'),
      modalClose = document.querySelectorAll('.modal__close'),
      modalCard = document.querySelectorAll('.modal__card')

/* Show modal */
cardBtn.forEach((card, i) => {
    card.addEventListener('click', () => {
        modal[i].classList.add('active-modal')
    })
})

/* Hide modal */
modalClose.forEach((closeBtn) => {
    closeBtn.addEventListener('click', () => {
        modal.forEach((m) => {
            m.classList.remove('active-modal')
        })
    })
})

/* Hide modal on background click */
modal.forEach((m) => {
    m.addEventListener('click', () => {
        m.classList.remove('active-modal')
    })
})



/* =================PAYSTACK INTEGRATON========== */


