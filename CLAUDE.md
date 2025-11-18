hey claude, i wanted to build a good Django backend based project for a long time. today is the day. so, I wanted to created a Django application named TerraFreedom, for a long time. the idea is very simple -> to create a Django based lightweight, social media kind of app. when we open the url -> we get a beautiful, slick landing page, saying terraform and some punchline (for a social media kind of app). at the top navbar there are 2 options, sign up and log in. If i say login, it asks me credentials, if matches lets me enter. if does not match, we know. at sign up , we check if username/email id exists or not and if not we create the record in our database. LET Django's built in authentication handle this feature ok ?

inside the login, a person gets to see all the tweets(or we call it posts) done so far, in the homepage.the homepage contains a login info hidden inside profile icon, like it happens in most websites, at top right. on the homepage we see post button , just on top of the available posts section. one person, when clicks on the post button, gets to see the window of entering text. we can enter text, add images, can make a line as bold or italic if wanted, to make things catchy. we have 240 characters limit, same as twitter. once finished, we post it, and now the homepage appears, where each tweets are visible in sleek, sharp looking cards, and the new post is also there. only on the posts that are done by the person logged in, we can see a delete icon also if we hover on the card of that post

if anyone enters the main homepage url/admin (as there is admin support in Django) they can see all tweets, all medias inserted so far, and can remove if they want

Now this is the basic idea of mine, for this simple Django based twitter like platform, terrafreedom. There can be some great features and functionalities implemented and make it such an interesting project. Please brainstorm, find out and implement them too. 

As for database, we can use directly plug in database like SQLite, or if you want u can use postgres also but not required i guess

For getting a basic idea, follow this GitHub repo and read the code structure - https://github.com/Shantanu105/djangoproject/tree/main/chaiheadq

My only request to you is, please keep it a good looking UI also. Use tailwind, shadcn or acternity UI for the frontend and make a very sleek looking website.

Also update the readme files properly as required
