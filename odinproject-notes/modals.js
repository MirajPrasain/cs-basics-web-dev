openformbutton = document.getElementById('openModal')
modal = document.getElementById('myModal')

openformbutton.addEventListener('click', () => { 
  modal.style.display = 'flex'; //initially none, changed to flex 

} )


closeform = document.getElementById('close-button')

closeform.addEventListener('click', () => { 
  modal.style.display = 'none';
})
