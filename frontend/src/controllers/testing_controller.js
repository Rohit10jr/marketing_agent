// A simple Stimulus controller that logs "testing controller loaded" to the console

import { Controller } from "@hotwired/stimulus";

export default class extends Controller {
    connect() {
        console.log('testing controller loaded');
    }
}