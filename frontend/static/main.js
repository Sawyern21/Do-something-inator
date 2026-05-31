$(document).ready(function() {

    //AJAX for suggestActivity button
    $('#suggestActivity').click(function() {
        console.log("suggestActivity button clicked")
        
        $('#activityResult').text("Loading...");

        //grab whatevers in location field
        const userLocation = $('#userLocation').val().trim().toLowerCase()
        console.log("userLocation=", userLocation)
        
        //ajax request made
        $.ajax({
            url: '/api/activities', //route for app.py
            type: 'POST',
            contentType: 'application/json',
            data: JSON.stringify({location: userLocation.trim().replace(/\s+/g, ' ')}),
            caches: false,
            success: function(response) {  //main return function
                
                console.log("Success: ", response);
                $('#activityResult').text(response.activity);
            },
            error: function(xhr, status, error) {
                console.error('AJAX ERROR: ', error);
            }
        });
    });

    //AJAX for showActivities button
    $('#showActivities').click(function() {
        console.log('showActivities button clicked')
        
        $('#showResult').text("Loading...");

        //ajax request
        $.ajax({
            url: '/api/activities',
            type: 'GET',
            success: function(response) {

                $('#showResult').empty() //empty out text box

                console.log('Database data: ', response);
                
                Object.entries(response).forEach(([location, activities]) => {
                    //this block of code will work towards adding the deletion button for each activity under
                    //a header that is the location

                    //location header
                    const groupDiv = $(`<div class="location-group"></div`);
                    groupDiv.attr('data-location', location); //gives the location thats added an attribute so it can be
                    groupDiv.append(`<h3 class="location-header">${location}</h3>`);
                    const ul = $(`<ul class="activity-list"></ul>`);

                    //individual activity list
                    activities.forEach(activity => {
                        //embeds data directly into the html button
                        const li = $(`
                            <li class="activity-item">
                                <span>${activity}</span>
                                <button class="delete-btn" 
                                        data-location="${location}" 
                                        data-activity="${activity}">X</button>
                            </li>
                            `);
                            ul.append(li);
                    });
                    
                    groupDiv.append(ul);
                    $('#showResult').append(groupDiv);
                });                
            },
            error: function(xhr, status, error) {
                console.error("Failed to fetch saved activities:", error);
            }
        });
    });

    //Deletion ajax

    $('#showResult').on('click', '.delete-btn', function() {
        //read embedded data strings from clicked button
        const targetLocation = $(this).data('location');
        const targetActivity = $(this).data('activity');

        const safeLocation = encodeURIComponent(targetLocation || 'anywhere');
        const safeActivity = encodeURIComponent(targetActivity);

        const listItem = $(this).closest('.activity-item');

        //ajax for pression the x button DELETION
        $.ajax({
            url: `/api/activities/${safeLocation}/${safeActivity}`, //func call in flask
            type: 'DELETE',
            contentType: 'application/json',
            
            success: function(response) {
                console.log("Response from server:", response);
                listItem.fadeOut(300, function() {
                    $(this).remove();
                });
                if (response.location_removed) {
                    $(`.location-group[data-location="${response.location}"]`).fadeOut(300, function() {
                        $(this).remove();
                    })
                }
            },
            error: function(err) {
                console.error("Failed to delete: ", err);
            }
        });

    });
});